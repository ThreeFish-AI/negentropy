"""MinerU engine unit tests.

测试策略：
- 当 MinerU 未安装时：验证 is_available() 返回 False，convert() 返回 None
- 当 MinerU 已安装时：使用 mock 验证 Python API / CLI 降级转换流程
- 数据类完整性验证
- 设备感知后端解析
- content_list.json 输出归一化
- 结构化元素提取（表格、公式、图片）
- PDFProcessor 的 mineru/marker 方法调度
- 假的 mineru 命令：不装 MinerU 也走完整条 convert()
"""

import base64
import json
import logging
import os
import re
import shutil
import subprocess
import sys
import tempfile
import types
from pathlib import Path
from unittest.mock import patch

import pytest

from negentropy.perceives.pdf.mineru_engine import (
    MinerUConversionResult,
    MinerUEngine,
    MinerUFormula,
    MinerUImage,
    MinerUTable,
)


# ============================================================
# 数据类完整性
# ============================================================
class TestMinerUDataClasses:
    """验证 MinerU 标准化数据类的字段与默认值。"""

    def test_conversion_result_defaults(self) -> None:
        result = MinerUConversionResult(markdown="# Test")
        assert result.markdown == "# Test"
        assert result.tables == []
        assert result.images == []
        assert result.formulas == []
        assert result.code_blocks == []
        assert result.metadata == {}
        assert result.page_count == 0

    def test_conversion_result_full(self) -> None:
        result = MinerUConversionResult(
            markdown="# Full",
            tables=[MinerUTable(markdown="| A |", rows=1, columns=1)],
            images=[MinerUImage(page_number=0, caption="Fig 1")],
            formulas=[MinerUFormula(latex=r"\alpha", formula_type="inline")],
            code_blocks=[],
            metadata={"title": "Test Doc"},
            page_count=5,
        )
        assert result.page_count == 5
        assert len(result.tables) == 1
        assert len(result.images) == 1
        assert len(result.formulas) == 1
        assert len(result.code_blocks) == 0  # MinerU 不支持代码块

    def test_mineru_table_defaults(self) -> None:
        table = MinerUTable(markdown="| A | B |")
        assert table.rows == 0
        assert table.columns == 0
        assert table.page_number is None
        assert table.caption is None
        assert table.bbox is None
        assert table.html is None

    def test_mineru_table_with_html(self) -> None:
        table = MinerUTable(
            markdown="",
            html="<table><tr><td>Cell</td></tr></table>",
            rows=1,
            columns=1,
        )
        assert table.html == "<table><tr><td>Cell</td></tr></table>"
        assert table.markdown == ""

    def test_mineru_image_defaults(self) -> None:
        img = MinerUImage()
        assert img.page_number is None
        assert img.caption is None
        assert img.bbox is None
        assert img.filename is None
        assert img.local_path is None
        assert img.width is None
        assert img.height is None
        assert img.mime_type == "image/png"
        assert img.base64_data is None

    def test_mineru_image_with_all_fields(self) -> None:
        img = MinerUImage(
            page_number=1,
            caption="Figure 1",
            filename="img_0.png",
            local_path="/tmp/img_0.png",
            width=800,
            height=600,
            base64_data="abc123",
        )
        assert img.filename == "img_0.png"
        assert img.local_path == "/tmp/img_0.png"
        assert img.width == 800
        assert img.height == 600
        assert img.base64_data == "abc123"

    def test_mineru_formula_defaults(self) -> None:
        formula = MinerUFormula(latex=r"\sum")
        assert formula.formula_type == "block"
        assert formula.page_number is None
        assert formula.original_text == ""

    def test_mineru_formula_inline(self) -> None:
        formula = MinerUFormula(
            latex=r"\alpha + \beta",
            formula_type="inline",
            page_number=3,
            original_text="α+β",
        )
        assert formula.formula_type == "inline"
        assert formula.page_number == 3


# ============================================================
# 可用性检测
# ============================================================
class TestMinerUEngineAvailability:
    """测试 MinerU 可用性检测。"""

    def test_is_available_returns_bool(self) -> None:
        """返回值应为布尔类型。"""
        result = MinerUEngine.is_available()
        assert isinstance(result, bool)

    def test_convert_returns_none_when_unavailable(self) -> None:
        """MinerU 不可用时 convert() 应安全返回 None。"""
        engine = MinerUEngine()
        with patch.object(MinerUEngine, "is_available", return_value=False):
            result = engine.convert("/fake/path.pdf")
            assert result is None


# ============================================================
# 配置签名与设备后端
# ============================================================
class TestMinerUEngineConfigKey:
    """验证 MinerU 配置签名和设备后端解析。"""

    def test_default_config_key_includes_backend(self) -> None:
        engine = MinerUEngine()
        key = engine._config_key()
        assert "backend=" in key
        assert "device=" in key

    def test_explicit_backend_overrides(self) -> None:
        """用户显式指定 backend 应覆盖自动检测（合法值透传）。"""
        engine = MinerUEngine(backend="hybrid-auto-engine")
        backend = engine._resolve_device()
        assert backend == "hybrid-auto-engine"

    def test_mps_device_with_mlx_available_picks_vlm_auto(self) -> None:
        """MPS + mlx_vlm 可用 → vlm-auto-engine（MinerU 内部命中 mlx-engine）。"""
        engine = MinerUEngine(device="mps")
        with patch.object(
            MinerUEngine, "_probe_mlx_engine_eligibility", return_value=True
        ):
            backend = engine._resolve_device()
        assert backend == "vlm-auto-engine"

    def test_mps_device_without_mlx_degrades_to_pipeline(self) -> None:
        """MPS 但 mlx_vlm 不满足 → pipeline，避免 vlm-auto-engine 回退 transformers。"""
        engine = MinerUEngine(device="mps")
        with patch.object(
            MinerUEngine, "_probe_mlx_engine_eligibility", return_value=False
        ):
            backend = engine._resolve_device()
        assert backend == "pipeline"

    def test_mps_backend_pref_overrides_probe(self) -> None:
        """settings.mineru_mps_backend != 'auto' 时绕过 mlx 探测直接采用。"""
        engine = MinerUEngine(device="mps")
        with patch.object(
            MinerUEngine, "_read_mps_backend_pref", return_value="pipeline"
        ):
            with patch.object(
                MinerUEngine, "_probe_mlx_engine_eligibility", return_value=True
            ):
                backend = engine._resolve_device()
        assert backend == "pipeline"

    def test_cuda_device_maps_to_pipeline(self) -> None:
        """CUDA 设备应映射到 pipeline 后端。"""
        engine = MinerUEngine(device="cuda")
        backend = engine._resolve_device()
        assert backend == "pipeline"

    def test_cpu_device_maps_to_pipeline(self) -> None:
        """CPU 设备应映射到 pipeline 后端。"""
        engine = MinerUEngine(device="cpu")
        backend = engine._resolve_device()
        assert backend == "pipeline"

    def test_auto_device_detection_apple_with_mlx(self) -> None:
        """auto 设备 + Apple Silicon + mlx_vlm 可用 → vlm-auto-engine。"""
        engine = MinerUEngine(device="auto")
        with patch.object(MinerUEngine, "_is_apple_silicon", return_value=True):
            with patch.object(
                MinerUEngine, "_probe_mlx_engine_eligibility", return_value=True
            ):
                backend = engine._resolve_device()
        assert backend == "vlm-auto-engine"

    def test_auto_device_detection_non_apple(self) -> None:
        """auto 设备 + 非 Apple → pipeline。"""
        engine = MinerUEngine(device="auto")
        with patch.object(MinerUEngine, "_is_apple_silicon", return_value=False):
            backend = engine._resolve_device()
        assert backend == "pipeline"

    def test_is_apple_silicon_returns_bool(self) -> None:
        result = MinerUEngine._is_apple_silicon()
        assert isinstance(result, bool)

    @patch(
        "negentropy.perceives.pdf.engines.mineru.platform.system", return_value="Darwin"
    )
    @patch(
        "negentropy.perceives.pdf.engines.mineru.platform.machine", return_value="arm64"
    )
    def test_apple_silicon_detected(
        self, _mock_machine: object, _mock_system: object
    ) -> None:
        assert MinerUEngine._is_apple_silicon() is True

    @patch(
        "negentropy.perceives.pdf.engines.mineru.platform.system", return_value="Linux"
    )
    @patch(
        "negentropy.perceives.pdf.engines.mineru.platform.machine",
        return_value="x86_64",
    )
    def test_not_apple_silicon(
        self, _mock_machine: object, _mock_system: object
    ) -> None:
        assert MinerUEngine._is_apple_silicon() is False

    def test_different_configs_produce_different_keys(self) -> None:
        e1 = MinerUEngine(device="cpu")
        e2 = MinerUEngine(device="mps")
        assert e1._config_key() != e2._config_key()

    def test_resolved_backend_cached(self) -> None:
        """多次调用 _resolve_device 应返回相同的缓存结果。"""
        engine = MinerUEngine(backend="pipeline")
        first = engine._resolve_device()
        second = engine._resolve_device()
        assert first == second == "pipeline"


# ============================================================
# 输出目录管理
# ============================================================
class TestMinerUOutputDir:
    """验证输出目录自动创建逻辑。"""

    def test_ensure_output_dir_creates_temp(self) -> None:
        """未指定 output_dir 时应自动创建临时目录。"""
        engine = MinerUEngine()
        output_dir = engine._ensure_output_dir()
        assert output_dir.exists()
        assert output_dir.is_dir()

    def test_ensure_output_dir_uses_specified_root(self, tmp_path: Path) -> None:
        """指定 output_dir 时在其**下**创建唯一子目录（保持切片隔离，尊重根路径）。"""
        root = tmp_path / "mineru_out"
        engine = MinerUEngine(output_dir=str(root))
        output_dir = engine._ensure_output_dir()
        assert output_dir.exists()
        # 实际目录是 root 下的唯一子目录，而非 root 本身
        assert output_dir.parent == root
        assert output_dir != root

    def test_ensure_output_dir_isolated_across_calls(self, tmp_path: Path) -> None:
        """跨 convert 调用（切片）每次得到独立目录——防止 rglob 命中前切片遗留
        content_list.json 导致公式/表格/图片跨切片泄漏（ISSUE：auto_batch 泄漏）。"""
        # 未指定根：两次调用目录不同
        engine = MinerUEngine()
        d1 = engine._ensure_output_dir()
        d2 = engine._ensure_output_dir()
        assert d1 != d2, "同一引擎复用时两次 convert 必须用独立目录"
        # 指定根：两次调用在同一根下但子目录不同
        root = tmp_path / "specified"
        engine2 = MinerUEngine(output_dir=str(root))
        e1 = engine2._ensure_output_dir()
        e2 = engine2._ensure_output_dir()
        assert e1 != e2
        assert e1.parent == root and e2.parent == root


# ============================================================
# content_list.json 输出归一化
# ============================================================
class TestMinerUNormalizeOutput:
    """验证 MinerU 输出归一化逻辑。"""

    def _make_content_list(self, tmp_path: Path) -> Path:
        """在输出目录中创建 content_list.json。"""
        content_list = [
            {"type": "text", "text": "Hello world", "page_no": 0},
            {
                "type": "table",
                "markdown": "| A | B |\n|---|---|\n| 1 | 2 |",
                "page_no": 0,
                "bbox": [10.0, 20.0, 300.0, 100.0],
            },
            {
                "type": "equation",
                "latex": r"E = mc^2",
                "format": "block",
                "page_no": 1,
            },
            {
                "type": "image",
                "img_path": "images/fig1.png",
                "text": "Figure 1",
                "page_no": 1,
            },
        ]
        content_list_path = tmp_path / "content_list.json"
        content_list_path.write_text(json.dumps(content_list), encoding="utf-8")
        return content_list_path

    def test_normalize_output_success(self, tmp_path: Path) -> None:
        """正常 content_list.json 应被正确解析。"""
        self._make_content_list(tmp_path)
        engine = MinerUEngine()
        result = engine._normalize_output(tmp_path, str(tmp_path / "test.pdf"))
        assert result is not None
        assert isinstance(result, MinerUConversionResult)
        assert "Hello world" in result.markdown
        assert len(result.tables) == 1
        assert result.tables[0].rows == 2  # header + 1 data row
        assert result.tables[0].columns == 2
        assert len(result.formulas) >= 1
        assert len(result.images) >= 1

    def test_normalize_output_missing_content_list(self, tmp_path: Path) -> None:
        """缺少 content_list.json 时应返回 None。"""
        engine = MinerUEngine()
        result = engine._normalize_output(tmp_path, str(tmp_path / "test.pdf"))
        assert result is None

    def test_normalize_output_invalid_json(self, tmp_path: Path) -> None:
        """无效 JSON 应返回 None。"""
        (tmp_path / "content_list.json").write_text("not json", encoding="utf-8")
        engine = MinerUEngine()
        result = engine._normalize_output(tmp_path, str(tmp_path / "test.pdf"))
        assert result is None

    def test_normalize_output_non_array_json(self, tmp_path: Path) -> None:
        """非数组 JSON 应返回 None。"""
        (tmp_path / "content_list.json").write_text(
            '{"key": "value"}', encoding="utf-8"
        )
        engine = MinerUEngine()
        result = engine._normalize_output(tmp_path, str(tmp_path / "test.pdf"))
        assert result is None


# ============================================================
# Markdown 文件读取
# ============================================================
class TestMinerUMarkdownRead:
    """验证 Markdown 文件读取与 content_list 拼接降级。"""

    def test_read_markdown_from_auto_dir(self, tmp_path: Path) -> None:
        """auto/ 目录下的 .md 文件应被正确读取。"""
        auto_dir = tmp_path / "auto"
        auto_dir.mkdir()
        (auto_dir / "test.md").write_text("# Title\n\nContent", encoding="utf-8")
        engine = MinerUEngine()
        result = engine._read_markdown_output(tmp_path)
        assert "# Title" in result

    def test_read_markdown_recursive(self, tmp_path: Path) -> None:
        """auto/ 不存在时应递归搜索 .md 文件。"""
        sub = tmp_path / "subdir"
        sub.mkdir()
        (sub / "output.md").write_text("Recursive content", encoding="utf-8")
        engine = MinerUEngine()
        result = engine._read_markdown_output(tmp_path)
        assert "Recursive content" in result

    def test_read_markdown_empty_dir(self, tmp_path: Path) -> None:
        """空目录应返回空字符串。"""
        engine = MinerUEngine()
        result = engine._read_markdown_output(tmp_path)
        assert result == ""

    def test_assemble_from_content_list(self) -> None:
        """content_list 拼接应生成 Markdown。"""
        content_list = [
            {"type": "text", "text": "Hello"},
            {"type": "equation", "latex": r"x^2"},
            {"type": "image", "img_path": "fig.png", "text": "Fig"},
            {"type": "table", "markdown": "| A |"},
        ]
        engine = MinerUEngine()
        result = engine._assemble_markdown_from_content_list(content_list)
        assert "Hello" in result
        assert "$$" in result
        assert "fig.png" in result
        assert "| A |" in result


# ============================================================
# 结构化元素提取
# ============================================================
class TestMinerUStructuredExtraction:
    """验证表格、公式、图片、代码块提取。"""

    def test_extract_tables(self) -> None:
        content_list = [
            {
                "type": "table",
                "markdown": "| A | B |\n|---|---|\n| 1 | 2 |",
                "page_no": 0,
                "text": "Table caption",
            },
        ]
        engine = MinerUEngine()
        tables = engine._extract_tables(content_list)
        assert len(tables) == 1
        assert tables[0].rows == 2  # header + 1 data row
        assert tables[0].columns == 2
        assert tables[0].caption == "Table caption"
        assert tables[0].page_number == 0

    def test_extract_tables_html_fallback(self) -> None:
        content_list = [
            {
                "type": "table",
                "html": "<table><tr><td>A</td><td>B</td></tr></table>",
                "page_no": 1,
            },
        ]
        engine = MinerUEngine()
        tables = engine._extract_tables(content_list)
        assert len(tables) == 1
        assert tables[0].html is not None

    def test_extract_formulas_from_content_list(self) -> None:
        content_list = [
            {
                "type": "equation",
                "latex": r"\sum_i x_i",
                "format": "block",
                "page_no": 0,
            },
            {"type": "equation", "latex": r"\alpha", "format": "inline", "page_no": 0},
        ]
        engine = MinerUEngine()
        formulas = engine._extract_formulas(content_list, "")
        assert len(formulas) >= 2
        block_formulas = [f for f in formulas if f.formula_type == "block"]
        inline_formulas = [f for f in formulas if f.formula_type == "inline"]
        assert len(block_formulas) >= 1
        assert len(inline_formulas) >= 1

    def test_extract_formulas_from_markdown(self) -> None:
        md = r"Inline $x^2$ and block: $$E = mc^2$$"
        engine = MinerUEngine()
        formulas = engine._extract_formulas([], md)
        assert len(formulas) == 2

    def test_extract_formulas_deduplication(self) -> None:
        """content_list 和 Markdown 中的相同公式应去重。"""
        content_list = [
            {"type": "equation", "latex": r"E=mc^2", "format": "block", "page_no": 0},
        ]
        md = r"$$E=mc^2$$"
        engine = MinerUEngine()
        formulas = engine._extract_formulas(content_list, md)
        latex_values = [f.latex for f in formulas]
        assert latex_values.count("E=mc^2") == 1

    def test_extract_formulas_v3_text_format_with_bbox(self) -> None:
        """MinerU v3.x content_list 用 ``text`` 字段（已含 ``$$``）+ ``text_format``
        + ``page_idx`` + ``bbox`` 表达公式；旧代码读 ``latex``/``format``/``page_no``
        全错位，导致结构化公式被静默丢弃。本用例锁定 v3.x schema 兼容。"""
        content_list = [
            {
                "type": "equation",
                "text": "$$\nC = \\bigcup_e Char(e)\\tag{2}\n$$",
                "text_format": "latex",
                "page_idx": 3,
                "bbox": [431.0, 225.0, 564.0, 258.0],
            },
            {
                "type": "equation",
                "text": "$E_{ref}$",
                "text_format": "latex",
                "page_idx": 4,
                "bbox": [120.0, 300.0, 160.0, 312.0],
            },
        ]
        engine = MinerUEngine()
        formulas = engine._extract_formulas(content_list, "")
        # 两条结构化公式都应被识别（不再因字段名错位丢失）
        assert len(formulas) == 2
        block = next(f for f in formulas if f.formula_type == "block")
        # ``$$`` 包裹必须被剥离，留下纯 LaTeX
        assert block.latex == r"C = \bigcup_e Char(e)\tag{2}"
        assert block.page_number == 3
        assert block.bbox == (431.0, 225.0, 564.0, 258.0)
        # 行内公式 ``$..$`` 包裹也剥离
        inline = next(f for f in formulas if f.formula_type == "inline")
        assert inline.latex == "E_{ref}"
        assert inline.page_number == 4

    def test_extract_formulas_v3_dedup_against_markdown(self) -> None:
        """Strategy 1（v3.x content_list 剥 $$ 后写入 seen_latex）应与 Strategy 2
        （markdown 正则提取的纯 LaTeX）互通去重，避免同一公式重复入栈。"""
        content_list = [
            {
                "type": "equation",
                "text": "$$\nE=mc^2\n$$",
                "text_format": "latex",
                "page_idx": 0,
                "bbox": [0.0, 0.0, 100.0, 20.0],
            },
        ]
        md = "Some text $$E=mc^2$$ inline."
        engine = MinerUEngine()
        formulas = engine._extract_formulas(content_list, md)
        # 仅保留一条（Strategy 1 优先，含 bbox/page_number）
        assert len(formulas) == 1
        assert formulas[0].latex == "E=mc^2"
        assert formulas[0].bbox == (0.0, 0.0, 100.0, 20.0)
        assert formulas[0].page_number == 0

    def test_extract_images(self, tmp_path: Path) -> None:
        content_list = [
            {
                "type": "image",
                "img_path": "images/fig1.png",
                "text": "Figure 1",
                "page_no": 0,
                "bbox": [10, 20, 100, 200],
            },
        ]
        engine = MinerUEngine()
        images = engine._extract_images(content_list, tmp_path)
        assert len(images) == 1
        assert images[0].caption == "Figure 1"
        assert images[0].page_number == 0
        assert images[0].filename == "fig1.png"

    def test_extract_images_empty_list(self, tmp_path: Path) -> None:
        engine = MinerUEngine()
        images = engine._extract_images([], tmp_path)
        assert images == []

    def test_extract_code_blocks_always_empty(self) -> None:
        """MinerU 不支持代码块检测，始终返回空列表。"""
        engine = MinerUEngine()
        assert engine._extract_code_blocks([{"type": "text"}]) == []
        assert engine._extract_code_blocks([]) == []

    def test_extract_metadata(self, tmp_path: Path) -> None:
        """元数据应包含 source、filename 等字段。"""
        pdf_path = str(tmp_path / "test.pdf")
        # 创建测试 PDF 文件
        Path(pdf_path).write_bytes(b"%PDF-1.4 fake")
        content_list = [
            {"type": "text", "text": "Hello", "page_no": 0},
            {"type": "text", "text": "World", "page_no": 3},
        ]
        engine = MinerUEngine()
        meta = engine._extract_metadata(content_list, pdf_path)
        assert meta["source"] == "mineru"
        assert meta["filename"] == "test.pdf"
        assert meta["first_page"] == 0
        assert meta["last_page"] == 3
        assert meta["file_size"] > 0

    def test_extract_page_count(self) -> None:
        content_list = [
            {"type": "text", "page_no": 0},
            {"type": "text", "page_no": 4},
        ]
        engine = MinerUEngine()
        count = engine._extract_page_count(content_list)
        assert count == 5  # max(0, 4) + 1

    def test_extract_page_count_empty(self) -> None:
        engine = MinerUEngine()
        assert engine._extract_page_count([]) == 0


# ============================================================
# bbox 提取
# ============================================================
class TestMinerUBbox:
    """验证 bbox 提取逻辑。"""

    def test_list_bbox(self) -> None:
        item = {"bbox": [10.0, 20.0, 300.0, 100.0]}
        result = MinerUEngine._extract_bbox_from_item(item)
        assert result == (10.0, 20.0, 300.0, 100.0)

    def test_dict_bbox(self) -> None:
        item = {"bbox": {"x0": 1, "y0": 2, "x1": 3, "y1": 4}}
        result = MinerUEngine._extract_bbox_from_item(item)
        assert result == (1.0, 2.0, 3.0, 4.0)

    def test_dict_bbox_alt_keys(self) -> None:
        item = {"bbox": {"left": 5, "top": 10, "right": 50, "bottom": 100}}
        result = MinerUEngine._extract_bbox_from_item(item)
        assert result == (5.0, 10.0, 50.0, 100.0)

    def test_no_bbox(self) -> None:
        assert MinerUEngine._extract_bbox_from_item({}) is None

    def test_invalid_bbox(self) -> None:
        assert MinerUEngine._extract_bbox_from_item({"bbox": "invalid"}) is None


# ============================================================
# 表格维度解析
# ============================================================
class TestMinerUTableDimensions:
    """验证 Markdown / HTML 表格维度解析。"""

    def test_markdown_table_dimensions(self) -> None:
        content = "| A | B |\n|---|---|\n| 1 | 2 |\n| 3 | 4 |"
        engine = MinerUEngine()
        rows, cols = engine._parse_table_dimensions(content)
        assert rows == 3  # header + 2 data rows
        assert cols == 2

    def test_html_table_dimensions(self) -> None:
        content = (
            "<table><tr><td>A</td><td>B</td></tr><tr><td>1</td><td>2</td></tr></table>"
        )
        engine = MinerUEngine()
        rows, cols = engine._parse_table_dimensions(content, is_html=True)
        assert rows == 2
        assert cols == 2  # 4 cells / 2 rows = 2 cols


# ============================================================
# convert() 转换流程（mock）
# ============================================================
class TestMinerUEngineConvert:
    """验证 convert() 的 Python API / CLI 降级流程。"""

    def test_convert_returns_none_when_unavailable(self) -> None:
        engine = MinerUEngine()
        with patch.object(MinerUEngine, "is_available", return_value=False):
            assert engine.convert("/fake/path.pdf") is None

    def test_convert_via_python_api_success(self, tmp_path: Path) -> None:
        """Python API 成功时应直接返回结果。"""
        engine = MinerUEngine(output_dir=str(tmp_path))

        # 创建 content_list.json 以让 _normalize_output 成功
        content_list = [
            {"type": "text", "text": "Hello from API", "page_no": 0},
        ]
        (tmp_path / "content_list.json").write_text(
            json.dumps(content_list), encoding="utf-8"
        )

        mock_result = MinerUConversionResult(markdown="Hello from API", page_count=1)

        with (
            patch.object(MinerUEngine, "is_available", return_value=True),
            patch.object(engine, "_convert_via_python_api", return_value=mock_result),
        ):
            result = engine.convert(str(tmp_path / "test.pdf"))
            assert result is not None
            assert result.markdown == "Hello from API"

    def test_convert_fallback_to_cli(self, tmp_path: Path) -> None:
        """Python API 返回 None 时应降级到 CLI。"""
        engine = MinerUEngine(output_dir=str(tmp_path))

        cli_result = MinerUConversionResult(markdown="CLI output", page_count=1)

        with (
            patch.object(MinerUEngine, "is_available", return_value=True),
            patch.object(engine, "_convert_via_python_api", return_value=None),
            patch.object(engine, "_convert_via_cli", return_value=cli_result),
        ):
            result = engine.convert(str(tmp_path / "test.pdf"))
            assert result is not None
            assert result.markdown == "CLI output"

    def test_convert_both_fail(self, tmp_path: Path) -> None:
        """Python API 和 CLI 都失败时应返回 None。"""
        engine = MinerUEngine(output_dir=str(tmp_path))

        with (
            patch.object(MinerUEngine, "is_available", return_value=True),
            patch.object(engine, "_convert_via_python_api", return_value=None),
            patch.object(engine, "_convert_via_cli", return_value=None),
        ):
            result = engine.convert(str(tmp_path / "test.pdf"))
            assert result is None


# ============================================================
# PDFProcessor MinerU/Marker 方法调度
# ============================================================
class TestPDFProcessorMinerUIntegration:
    """验证 PDFProcessor 的 mineru/marker 调度逻辑。"""

    def test_supported_methods_includes_mineru(self) -> None:
        """supported_methods 应包含 'mineru'。"""
        from negentropy.perceives.pdf.processor import PDFProcessor

        proc = PDFProcessor(enable_enhanced_features=False)
        assert "mineru" in proc.supported_methods
        proc.cleanup()

    def test_supported_methods_includes_marker(self) -> None:
        """supported_methods 应包含 'marker'。"""
        from negentropy.perceives.pdf.processor import PDFProcessor

        proc = PDFProcessor(enable_enhanced_features=False)
        assert "marker" in proc.supported_methods
        proc.cleanup()

    @pytest.mark.asyncio
    async def test_mineru_method_unavailable_returns_error(self) -> None:
        """mineru 方法在引擎不可用时应返回错误。"""
        from negentropy.perceives.pdf.processor import PDFProcessor

        proc = PDFProcessor(enable_enhanced_features=False, prefer_docling=False)
        try:
            with tempfile.NamedTemporaryFile(suffix=".pdf", delete=False) as f:
                f.write(b"%PDF-1.4 fake")
                pdf_path = f.name

            with patch(
                "negentropy.perceives.pdf.engines.mineru.MinerUEngine.is_available",
                return_value=False,
            ):
                result = await proc.process_pdf(pdf_path, method="mineru")
                assert result["success"] is False
        finally:
            proc.cleanup()
            Path(pdf_path).unlink(missing_ok=True)

    @pytest.mark.asyncio
    async def test_marker_method_unavailable_returns_error(self) -> None:
        """marker 方法在引擎不可用时应返回错误。"""
        from negentropy.perceives.pdf.processor import PDFProcessor

        proc = PDFProcessor(enable_enhanced_features=False, prefer_docling=False)
        try:
            with tempfile.NamedTemporaryFile(suffix=".pdf", delete=False) as f:
                f.write(b"%PDF-1.4 fake")
                pdf_path = f.name

            with patch(
                "negentropy.perceives.pdf.marker_engine.MarkerEngine.is_available",
                return_value=False,
            ):
                result = await proc.process_pdf(pdf_path, method="marker")
                assert result["success"] is False
        finally:
            proc.cleanup()
            Path(pdf_path).unlink(missing_ok=True)


# ============================================================
# 假的 mineru 命令：整条 convert() 走一遍
# ============================================================
# 照 MinerU 3.x 的规矩产出：页码从 0 数、--end 那一页算在内、范围为空就报错退出；
# 产物在 <输出>/<文档名>/<后端目录>/ 下，page_idx 从这一段的首页重新数起，
# 图在同级 images/ 里，名字由整页内容、段内页号和位置算出来。
# 表格都有整表截图：认出内容的写成 HTML，正文只引用格子里嵌的图；没认出的拿截图顶上。
# 格子里的图只按内容命名，同一个图标出现两次就是同一个文件。
# 「PDF」是一份 JSON：外层是页，内层是这一页的块。
_FAKE_MINERU = """\
import argparse
import hashlib
import json
import sys
from pathlib import Path

parser = argparse.ArgumentParser()
parser.add_argument("-p", type=Path)
parser.add_argument("-o", type=Path)
parser.add_argument("-b")
parser.add_argument("--start", type=int, default=0)
parser.add_argument("--end", type=int)
args = parser.parse_args()

pages = json.loads(args.p.read_text(encoding="utf-8"))
last = len(pages) - 1 if args.end is None else min(args.end, len(pages) - 1)
if not 0 <= args.start <= last:
    sys.exit("Requested page range is empty")

backend_dir = {"pipeline": "auto", "vlm": "vlm", "hybrid": "hybrid_auto"}
out = args.o / args.p.stem / backend_dir[args.b.split("-")[0]]
(out / "images").mkdir(parents=True)


def save_image(key, pixels):
    path = f"images/{hashlib.sha256(key.encode()).hexdigest()}.jpg"
    (out / path).write_text(pixels, encoding="utf-8")
    return path


markdown, content_list = [], []
for page_idx, blocks in enumerate(pages[args.start : last + 1]):
    page = json.dumps(blocks)
    for position, block in enumerate(blocks):
        item = {"type": block["type"], "page_idx": page_idx}
        key = f"{block['type']}/{page}_{page_idx}_{position}"
        if block["type"] == "text":
            item["text"] = block["text"]
            markdown.append(block["text"])
        else:
            item["img_path"] = save_image(key, block["pixels"])
            if "cell" in block:
                cell = save_image(block["cell"], block["cell"])
                item["table_body"] = f'<table><tr><td><img src="{cell}"/></td></tr></table>'
                markdown.append(item["table_body"])
            elif not block.get("unreferenced"):
                markdown.append(f"![]({item['img_path']})")
        content_list.append(item)

name = args.p.stem
(out / f"{name}.md").write_text("\\n\\n".join(markdown), encoding="utf-8")
(out / f"{name}_content_list.json").write_text(
    json.dumps(content_list), encoding="utf-8"
)
"""


@pytest.fixture
def fake_mineru(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """把假的 ``mineru`` 放到 PATH 最前面；本机装没装 MinerU 都不影响结果。"""
    bin_dir = tmp_path / "bin"
    bin_dir.mkdir()
    command = bin_dir / "mineru"
    command.write_text(f"#!{sys.executable}\n{_FAKE_MINERU}", encoding="utf-8")
    command.chmod(0o755)
    monkeypatch.setenv("PATH", f"{bin_dir}{os.pathsep}{os.environ['PATH']}")
    monkeypatch.setitem(sys.modules, "mineru", None)
    monkeypatch.setattr(MinerUEngine, "is_available", staticmethod(lambda: True))
    # 失败时引擎会 pkill 整机的 mineru-api，测试里不能真杀
    monkeypatch.setattr(
        MinerUEngine, "_cleanup_residual_processes", staticmethod(lambda: None)
    )


@pytest.fixture
def engine_in_process(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """引擎在本进程里跑：平时的 worker 是子进程，看不到 ``fake_mineru`` 的打桩。

    临时目录换成一个软链接，macOS 的 ``/var`` 就是这样：路径一旦被 resolve，
    就跟引擎给的对不上。
    """
    from negentropy.perceives.infra import EngineWorkerPool, engine_worker

    pool = EngineWorkerPool(isolation="inline")
    monkeypatch.setattr(engine_worker, "_pool_singleton", pool)
    (tmp_path / "real_tmp").mkdir()
    (tmp_path / "tmp").symlink_to(tmp_path / "real_tmp", target_is_directory=True)
    monkeypatch.setattr(tempfile, "tempdir", str(tmp_path / "tmp"))


@pytest.mark.skipif(
    sys.platform == "win32", reason="Windows 按名字只找 .exe，放不了脚本当假命令"
)
@pytest.mark.usefixtures("fake_mineru")
class TestMinerUConvertWithFakeCommand:
    """假的 ``mineru`` 命令配真的 ``convert()``：参数、产物目录、归一化一起验。"""

    @staticmethod
    def _write_pdf(tmp_path: Path, pages: list) -> str:
        pdf = tmp_path / "paper.pdf"
        pdf.write_text(json.dumps(pages), encoding="utf-8")
        return str(pdf)

    @pytest.fixture
    def six_pages(self, tmp_path: Path) -> str:
        return self._write_pdf(
            tmp_path,
            [[{"type": "text", "text": f"第 {n} 页正文"}] for n in range(1, 7)],
        )

    @pytest.mark.parametrize(
        ("page_range", "expected"),
        [
            ((3, 4), [4]),
            ((0, 3), [1, 2, 3]),
            ((4, 99), [5, 6]),
            (None, [1, 2, 3, 4, 5, 6]),
        ],
    )
    def test_converts_only_requested_pages(
        self, six_pages: str, tmp_path: Path, page_range, expected: list[int]
    ) -> None:
        """page_range 不含结束页，MinerU 的 --end 含：转出来的页要正好对上。"""
        engine = MinerUEngine(output_dir=str(tmp_path / "out"), backend="pipeline")
        result = engine.convert(six_pages, page_range=page_range)

        assert result is not None
        assert [int(n) for n in re.findall(r"第 (\d) 页", result.markdown)] == expected

    def test_consecutive_ranges_join_without_repeated_pages(
        self, six_pages: str, tmp_path: Path
    ) -> None:
        """整篇按段转再拼起来，接缝处不重页也不漏页。"""
        engine = MinerUEngine(output_dir=str(tmp_path / "out"), backend="pipeline")
        parts = [
            engine.convert(six_pages, page_range=r) for r in [(0, 2), (2, 4), (4, 6)]
        ]

        joined = "\n".join(part.markdown for part in parts if part is not None)
        assert [int(n) for n in re.findall(r"第 (\d) 页", joined)] == [1, 2, 3, 4, 5, 6]

    def test_empty_range_never_launches_mineru(
        self, six_pages: str, tmp_path: Path
    ) -> None:
        """(0, 0) 减一后是 -1，Python API 会当成转到最后一页，得在启动前拦下。"""
        engine = MinerUEngine(output_dir=str(tmp_path / "out"), backend="pipeline")
        assert engine.convert(six_pages, page_range=(3, 3)) is None
        assert engine.convert(six_pages, page_range=(0, 0)) is None
        assert not (tmp_path / "out").exists()

    @staticmethod
    def _save_like_cli(result: MinerUConversionResult, dest: Path) -> list[Path]:
        """照命令行的走法把图拷到正文旁边，返回正文引用的每张图该在的位置。"""
        from negentropy.perceives.cli.commands.parse_pdf import _copy_image_assets
        from negentropy.perceives.pdf.processor import PDFProcessor

        built = PDFProcessor(enable_enhanced_features=False)._build_result_from_engine(
            result, "mineru", "paper.pdf", False, "markdown"
        )
        _copy_image_assets(types.SimpleNamespace(**built), str(dest / "paper.md"))
        refs = re.findall(r'(?:!\[\]\(|<img src=")([^")]+)', built["markdown"])
        return [dest / ref for ref in refs]

    @pytest.mark.parametrize(
        "backend", ["pipeline", "vlm-auto-engine", "hybrid-auto-engine"]
    )
    def test_images_land_next_to_markdown(self, tmp_path: Path, backend: str) -> None:
        """图在 <文档名>/<后端目录>/images/ 里，三种后端的目录名各不相同。"""
        pdf = self._write_pdf(tmp_path, [[{"type": "image", "pixels": "图 1"}]])
        engine = MinerUEngine(output_dir=str(tmp_path / "out"), backend=backend)
        result = engine.convert(pdf)

        assert result is not None
        (saved,) = self._save_like_cli(result, tmp_path)
        assert saved.read_text(encoding="utf-8") == "图 1"

    def test_images_of_two_ranges_do_not_overwrite_each_other(
        self, tmp_path: Path
    ) -> None:
        """两段的首图段内页号与位置都一样，落到同一个 images/ 也不能互相盖掉。"""
        pdf = self._write_pdf(
            tmp_path, [[{"type": "image", "pixels": f"图 {n}"}] for n in (1, 2)]
        )
        engine = MinerUEngine(output_dir=str(tmp_path / "out"), backend="pipeline")
        saved = []
        for page_range in [(0, 1), (1, 2)]:
            result = engine.convert(pdf, page_range=page_range)
            assert result is not None
            saved += self._save_like_cli(result, tmp_path)

        assert [p.read_text(encoding="utf-8") for p in saved] == ["图 1", "图 2"]

    def test_every_image_referenced_by_markdown_is_delivered(
        self, tmp_path: Path
    ) -> None:
        """图表、没认出内容的表格、格子里嵌的图都不归 image 类型，正文照样引用。"""
        pdf = self._write_pdf(
            tmp_path,
            [
                [
                    {"type": "image", "pixels": "照片"},
                    {"type": "chart", "pixels": "柱状图"},
                    {"type": "table", "pixels": "没认出内容的表格"},
                    {"type": "table", "pixels": "整表截图", "cell": "格子里的图标"},
                ]
            ],
        )
        engine = MinerUEngine(output_dir=str(tmp_path / "out"), backend="pipeline")
        result = engine.convert(pdf)
        assert result is not None
        saved = self._save_like_cli(result, tmp_path)

        expected = ["照片", "柱状图", "没认出内容的表格", "格子里的图标"]
        assert [p.read_text(encoding="utf-8") for p in saved] == expected
        # 正文没引用的整表截图不跟着交出来
        assert sorted((tmp_path / "images").iterdir()) == sorted(saved)

    def test_missing_referenced_image_is_logged(
        self, tmp_path: Path, caplog: pytest.LogCaptureFixture
    ) -> None:
        """正文引用了、文件却不在：交不出图，至少留一条日志。"""
        pdf = self._write_pdf(
            tmp_path, [[{"type": "text", "text": "![](images/lost.jpg)"}]]
        )
        engine = MinerUEngine(output_dir=str(tmp_path / "out"), backend="pipeline")
        with caplog.at_level(logging.WARNING):
            result = engine.convert(pdf)

        assert result is not None
        assert result.images == []
        assert [m for m in caplog.messages if "图片未找到" in m and "lost.jpg" in m]

    # 引擎先列 image 条目、再列正文引用的其余图，次序跟正文对不上；
    # 图标被引用两次，lost.jpg 引用了但没有文件，还有一张图正文没引用。
    _MIXED_IMAGES = [
        {"type": "image", "pixels": "没被引用的图", "unreferenced": True},
        {"type": "table", "pixels": "整表截图", "cell": "图标"},
        {"type": "chart", "pixels": "柱状图"},
        {"type": "text", "text": "![](images/lost.jpg)"},
        {"type": "table", "pixels": "另一张整表截图", "cell": "图标"},
        {"type": "image", "pixels": "照片"},
    ]

    @pytest.mark.usefixtures("engine_in_process")
    async def test_mcp_client_gets_images_in_reference_order(
        self, tmp_path: Path
    ) -> None:
        """主应用按次序给图命名：第 i 项必须是正文第 i 处引用的那张。"""
        from fastmcp import Client

        from negentropy.perceives.tools import app

        pdf = self._write_pdf(tmp_path, [self._MIXED_IMAGES])
        add_resource = patch.object(app, "add_resource", wraps=app.add_resource)
        served = []
        async with Client(app) as client:
            with add_resource as spy:
                response = await client.call_tool(
                    "parse_pdf_to_markdown", {"pdf_source": pdf, "method": "mineru"}
                )
            data = response.structured_content
            for asset in data["image_assets"]:
                assert asset["mime_type"] == "image/jpeg"
                if asset["resource_uri"] is None:
                    served.append(None)
                    continue
                (content,) = await client.read_resource(asset["resource_uri"])
                assert content.mimeType == "image/jpeg"
                served.append(base64.b64decode(content.blob).decode("utf-8"))

        refs = re.findall(r'images/([^")]+)', data["content"])
        assert [a["filename"] for a in data["image_assets"]][: len(refs)] == refs
        assert served == ["图标", "柱状图", None, "图标", "照片", "没被引用的图"]
        assert spy.call_count == 4  # 重复引用的图标只注册一次

    @pytest.mark.usefixtures("engine_in_process")
    def test_cli_saves_each_image_once_under_its_own_name(self, tmp_path: Path) -> None:
        """命令行会同时看到两份图片清单，同一张图只抄一份，名字跟正文引用一致。"""
        from typer.testing import CliRunner

        from negentropy.perceives.cli.app import app

        pdf = self._write_pdf(tmp_path, [self._MIXED_IMAGES])
        saved = tmp_path / "saved"
        saved.mkdir()
        with patch.object(shutil, "copy2", wraps=shutil.copy2) as copy:
            result = CliRunner().invoke(
                app, ["parse-pdf", pdf, "-m", "mineru", "-o", str(saved / "paper.md")]
            )
        assert result.exit_code == 0, result.output

        names = {p.name for p in (saved / "images").iterdir()}
        refs = re.findall(r'images/([^")]+)', (saved / "paper.md").read_text("utf-8"))
        assert set(refs) - names == {"lost.jpg"}
        # 图标、柱状图、照片，加上没被引用的那张
        assert copy.call_count == len(names) == 4

    def test_reference_outside_images_dir_is_ignored(self, tmp_path: Path) -> None:
        """正文来自 PDF，不可信：借 ../ 指到别处的「图」不能读出来。"""
        (tmp_path / "private.png").write_text("别处的文件", encoding="utf-8")
        ref = f"images/{'../' * 5}private.png"
        pdf = self._write_pdf(
            tmp_path, [[{"type": "text", "text": f'![]({ref}) <img src="{ref}"/>'}]]
        )
        engine = MinerUEngine(output_dir=str(tmp_path / "out"), backend="pipeline")
        result = engine.convert(pdf)

        assert result is not None
        assert result.images == []


_BROKEN = 'echo "进度 10%" >&2; echo "boom-7431: weights file is truncated" >&2; exit 1'


def _replace_fake_mineru(tmp_path: Path, script: str) -> None:
    command = tmp_path / "bin" / "mineru"
    command.write_text(f"#!/bin/sh\n{script}\n", encoding="utf-8")


@pytest.mark.skipif(
    sys.platform == "win32", reason="Windows 按名字只找 .exe，放不了脚本当假命令"
)
@pytest.mark.usefixtures("fake_mineru", "engine_in_process")
class TestMinerUFailureReasons:
    """点名 mineru 时，失败要说得出原因，而不是「Unknown extraction error」。"""

    async def _convert(self, tmp_path: Path, script: str):
        from negentropy.perceives.ops.pdf import parse_pdf_to_markdown

        _replace_fake_mineru(tmp_path, script)
        pdf = tmp_path / "paper.pdf"
        pdf.write_text("[]", encoding="utf-8")
        response = await parse_pdf_to_markdown(str(pdf), method="mineru")
        assert not response.success
        assert response.error.startswith("MinerU 转换失败：")
        return response.error

    @pytest.mark.parametrize(
        ("script", "expected"),
        [
            (_BROKEN, ["退出码 1", "boom-7431"]),
            ("exit 3", ["退出码 3", "没有错误输出"]),
            ("exit 0", ["content_list.json"]),
            ('echo "model missing" >&2', ["content_list.json", "model missing"]),
            # -o 是第 4 个参数
            (
                'mkdir -p "$4/p/auto"; echo "[]" > "$4/p/auto/p_content_list.json"',
                ["正文是空的"],
            ),
        ],
    )
    async def test_reason_reaches_the_response(
        self, tmp_path: Path, script: str, expected: list[str]
    ) -> None:
        error = await self._convert(tmp_path, script)
        for text in expected:
            assert text in error

    async def test_only_the_tail_of_stderr_is_quoted(self, tmp_path: Path) -> None:
        noisy = 'i=0; while [ $i -lt 300 ]; do echo "line-$i" >&2; i=$((i+1)); done'
        error = await self._convert(tmp_path, f"{noisy}; exit 1")
        assert "line-299" in error and "line-200" not in error

    async def test_timeout_is_named(
        self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        def hang(cmd, **kwargs):
            raise subprocess.TimeoutExpired(cmd, kwargs["timeout"])

        monkeypatch.setattr(subprocess, "run", hang)
        assert "超过 600 秒" in await self._convert(tmp_path, "exit 0")

    async def test_missing_command_is_named(
        self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        monkeypatch.setenv("PATH", str(tmp_path / "nowhere"))
        assert "找不到 mineru 命令" in await self._convert(tmp_path, "exit 0")

    @pytest.mark.parametrize("remote", [False, True])
    def test_cli_says_why_and_keeps_the_old_file(
        self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch, remote: bool
    ) -> None:
        from fastmcp.client.transports import FastMCPTransport
        from typer.testing import CliRunner

        from negentropy.perceives.cli.app import app
        from negentropy.perceives.tools import app as server

        monkeypatch.setattr(
            "fastmcp.client.transports.StreamableHttpTransport",
            lambda **_: FastMCPTransport(server),
        )
        _replace_fake_mineru(tmp_path, _BROKEN)
        pdf, old = tmp_path / "paper.pdf", tmp_path / "paper.md"
        pdf.write_text("[]", encoding="utf-8")
        old.write_text("原来的内容", encoding="utf-8")
        where = ["--remote", "http://in-process"] if remote else []

        # 实时日志一输出，CliRunner 就收不到后面的内容
        logging.disable(logging.CRITICAL)
        try:
            result = CliRunner().invoke(
                app,
                ["parse-pdf", str(pdf), *where, "-m", "mineru", "-o", str(old)],
            )
        finally:
            logging.disable(logging.NOTSET)

        assert result.exit_code == 1, result.output
        assert "boom-7431" in result.output.strip().splitlines()[-1]
        assert old.read_text("utf-8") == "原来的内容"


async def test_engine_error_keeps_its_message_across_processes() -> None:
    """子进程里抛的 ``EngineError`` 到了父进程，原话不加类名前缀。"""
    from negentropy.perceives.infra.engine_worker import EngineError, EngineWorker

    class _Conn:
        def send(self, request):
            self.request_id = request["id"]

        def recv(self):
            return {
                "id": self.request_id,
                "ok": False,
                "exc_class": "EngineError",
                "error": "超过 600 秒没跑完",
            }

    worker = EngineWorker("mineru")
    worker._conn = _Conn()
    worker.is_alive = lambda: True
    with pytest.raises(EngineError, match="^超过 600 秒没跑完$"):
        await worker.call("convert", {})


class TestMinerUPageRangeArguments:
    """两条调用路径都要把不含尾的 page_range 换成 MinerU 的含尾页号。"""

    @pytest.mark.parametrize(
        ("page_range", "expected"),
        [
            ((3, 4), ["--start", "3", "--end", "3"]),
            ((0, 3), ["--start", "0", "--end", "2"]),
            (None, []),
        ],
    )
    def test_cli_command(self, page_range, expected: list[str]) -> None:
        cmd = MinerUEngine()._build_cli_cmd(
            "a.pdf", Path("out"), "pipeline", page_range
        )
        assert (
            cmd == ["mineru", "-p", "a.pdf", "-o", "out", "-b", "pipeline"] + expected
        )

    @pytest.mark.parametrize(
        ("page_range", "expected"),
        [((3, 4), (3, 3)), ((0, 3), (0, 2)), (None, (None, None))],
    )
    def test_python_api(
        self, page_range, expected, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        calls: list[dict] = []
        cli = types.ModuleType("mineru.cli")
        cli.pdf_parse = lambda **kwargs: calls.append(kwargs)  # type: ignore[attr-defined]
        monkeypatch.setitem(sys.modules, "mineru", types.ModuleType("mineru"))
        monkeypatch.setitem(sys.modules, "mineru.cli", cli)

        MinerUEngine(backend="pipeline")._convert_via_python_api(
            "a.pdf", tmp_path, page_range
        )

        (kwargs,) = calls
        assert (kwargs.get("start_page_id"), kwargs.get("end_page_id")) == expected


# ============================================================
# 缓存管理
# ============================================================
class TestMinerUEngineCacheManagement:
    """测试 converter 缓存管理。"""

    def test_reset_cache(self) -> None:
        MinerUEngine._converters["test_key"] = "dummy"
        MinerUEngine.reset_cache()
        assert len(MinerUEngine._converters) == 0

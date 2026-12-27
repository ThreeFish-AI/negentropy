"""``perceives parse-pdf`` / ``parse-pdfs``：页码参数、存盘、失败时的退出码，本地与 ``--remote`` 各跑一遍。"""

from __future__ import annotations

import json
import logging
import os
import re
import subprocess
import sys
from collections.abc import Callable, Iterator
from pathlib import Path
from typing import get_args
from unittest.mock import AsyncMock, Mock

import click
import fitz
import pytest
from click.testing import Result
from fastmcp.client.transports import FastMCPTransport
from typer.testing import CliRunner

from negentropy.perceives.cli.app import app
from negentropy.perceives.core.types import PDFMethod
from negentropy.perceives.models import (
    EMPTY_BODY_ERROR,
    BatchPDFResponse,
    ImageAssetModel,
    PDFResponse,
)
from negentropy.perceives.sdk import NegentropyPerceivesClient
from negentropy.perceives.tools import app as server


@pytest.fixture(autouse=True)
def _no_live_log() -> Iterator[None]:
    """仓库默认开着 pytest 实时日志，它一输出，CliRunner 就收不到后面的内容。"""
    logging.disable(logging.CRITICAL)
    yield
    logging.disable(logging.NOTSET)


def _response(**fields) -> PDFResponse:
    defaults = {
        "success": True,
        "pdf_source": "paper.pdf",
        "method": "mineru",
        "output_format": "markdown",
        "content": "正文",
        "conversion_time": 0.0,
    }
    return PDFResponse(**{**defaults, **fields})


@pytest.fixture
def convert(monkeypatch: pytest.MonkeyPatch) -> AsyncMock:
    """顶替真正的转换：命令行和 MCP 工具各自引用着它，两处都要换。"""
    mock = AsyncMock(return_value=_response())
    monkeypatch.setattr("negentropy.perceives.ops.pdf.parse_pdf_to_markdown", mock)
    monkeypatch.setattr("negentropy.perceives.tools.pdf._parse_pdf", mock)
    return mock


@pytest.fixture(params=["local", "remote"])
def perceives(
    request: pytest.FixtureRequest, monkeypatch: pytest.MonkeyPatch
) -> Callable[..., Result]:
    """同一条命令，本地与 ``--remote`` 各跑一遍；远程连的是进程里的服务，不开端口。"""
    where = []
    if request.param == "remote":
        monkeypatch.setattr(
            "fastmcp.client.transports.StreamableHttpTransport",
            lambda **_: FastMCPTransport(server),
        )
        where = ["--remote", "http://in-process"]
    return lambda *arguments: CliRunner().invoke(app, [*arguments, *where])


@pytest.fixture
def parse_pdf(perceives: Callable[..., Result]) -> Callable[..., Result]:
    return lambda *arguments: perceives("parse-pdf", "paper.pdf", *arguments)


@pytest.fixture
def engine_image(tmp_path: Path) -> Path:
    path = tmp_path / "engine" / "a1b2.png"
    path.parent.mkdir()
    path.write_bytes(b"png")
    return path


def _write_pdf(path: Path, *pages: str) -> None:
    """造一份真的 PDF；空串就是一页白纸。"""
    doc = fitz.open()
    for text in pages:
        page = doc.new_page()
        if text:
            page.insert_text((72, 72), text)
    doc.save(str(path))
    doc.close()


@pytest.mark.parametrize("method", ["pymupdf", "pypdf"])
def test_page_past_the_end_keeps_the_old_file(
    parse_pdf: Callable[..., Result],
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    method: str,
) -> None:
    """以前是 success=True、正文空串，把 -o 的文件写成 0 字节。"""
    monkeypatch.chdir(tmp_path)
    _write_pdf(tmp_path / "paper.pdf", "one", "two", "three")
    old = tmp_path / "paper.md"
    old.write_text("原来的内容", encoding="utf-8")

    result = parse_pdf(
        "-m", method, "--page-start", "3", "--page-end", "4", "-o", "paper.md"
    )

    assert result.exit_code == 1, result.output
    assert "全文共 3 页" in result.output
    assert old.read_text("utf-8") == "原来的内容"


def test_blank_page_keeps_the_old_file(
    parse_pdf: Callable[..., Result], tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """空白页以前写成 0 字节还报成功。"""
    monkeypatch.chdir(tmp_path)
    _write_pdf(tmp_path / "paper.pdf", "")
    old = tmp_path / "paper.md"
    old.write_text("原来的内容", encoding="utf-8")

    result = parse_pdf("-m", "pymupdf", "-o", "paper.md")

    assert result.exit_code == 1, result.output
    assert "正文是空的" in result.output and "扫描件" in result.output
    assert old.read_text("utf-8") == "原来的内容"
    assert not (tmp_path / "images").exists()


@pytest.mark.parametrize("content", ["", " \n\n\t", None])
def test_blank_reply_writes_nothing(
    convert: AsyncMock,
    parse_pdf: Callable[..., Result],
    engine_image: Path,
    tmp_path: Path,
    content: str | None,
) -> None:
    """``--remote`` 连的旧服务端会把空白正文说成成功：命令行这头同样不写、不搬图。"""
    asset = ImageAssetModel(filename="a1b2.png", image_path=str(engine_image))
    convert.return_value = _response(content=content, image_assets=[asset])
    old = tmp_path / "paper.md"
    old.write_text("原来的内容", encoding="utf-8")

    result = parse_pdf("-o", str(old))

    assert result.exit_code == 1, result.output
    assert old.read_text("utf-8") == "原来的内容"
    assert not (tmp_path / "images").exists()


@pytest.mark.parametrize("option", ["--page-start", "--page-end"])
def test_one_sided_page_range_is_rejected(
    convert: AsyncMock, parse_pdf: Callable[..., Result], option: str
) -> None:
    """只给一头时以前会不声不响地转全本。"""
    result = parse_pdf(option, "1")

    assert result.exit_code == 2
    output = click.unstyle(result.output)
    assert "--page-start" in output and "--page-end" in output
    convert.assert_not_called()


@pytest.mark.parametrize(
    ("arguments", "expected"),
    [([], None), (["--page-start", "0", "--page-end", "2"], [0, 2])],
)
def test_page_range_is_passed_through(
    convert: AsyncMock,
    parse_pdf: Callable[..., Result],
    arguments: list[str],
    expected: list[int] | None,
) -> None:
    result = parse_pdf(*arguments)

    assert result.exit_code == 0, result.output
    assert convert.call_args.kwargs["page_range"] == expected


def test_help_explains_page_range() -> None:
    result = CliRunner().invoke(app, ["parse-pdf", "--help"])
    assert "exclusive" in result.output
    assert "marker" in result.output  # marker 不支持页码范围


@pytest.mark.parametrize("command", ["parse-pdf", "parse-pdfs"])
def test_help_lists_every_method(command: str) -> None:
    result = CliRunner().invoke(app, [command, "--help"], env={"COLUMNS": "80"})
    # 只看 --method 这一段：后面 --page-range 的说明里也提到了 marker
    shown = re.sub(r"[│\s]+", " ", result.output).split("--output")[0]
    for method in get_args(PDFMethod):
        assert re.search(rf"\b{method}\b", shown), (method, shown)


def test_output_file_gets_content_and_images(
    convert: AsyncMock,
    parse_pdf: Callable[..., Result],
    engine_image: Path,
    tmp_path: Path,
) -> None:
    """``--remote`` 以前把 MCP 结果对象的 content 列表当正文写，必定抛 TypeError。"""
    asset = ImageAssetModel(filename="a1b2.png", image_path=str(engine_image))
    convert.return_value = _response(
        content="![](images/a1b2.png)", image_assets=[asset]
    )
    saved = tmp_path / "saved"
    saved.mkdir()
    result = parse_pdf("-o", str(saved / "paper.md"))

    assert result.exit_code == 0, result.output
    assert (saved / "paper.md").read_text("utf-8") == "![](images/a1b2.png)"
    assert (saved / "images" / "a1b2.png").read_bytes() == b"png"


@pytest.mark.parametrize("filename", ["../../stolen.png", ".."])
def test_images_stay_inside_images_dir(
    convert: AsyncMock,
    parse_pdf: Callable[..., Result],
    engine_image: Path,
    tmp_path: Path,
    filename: str,
) -> None:
    """``--remote`` 时文件名由对方给，不可信：不能借 ../ 写到 images/ 外面。"""
    asset = ImageAssetModel(filename=filename, image_path=str(engine_image))
    convert.return_value = _response(image_assets=[asset])
    saved = tmp_path / "some" / "where"
    saved.mkdir(parents=True)
    result = parse_pdf("-o", str(saved / "paper.md"))

    assert result.exit_code == 0, result.output
    files = {p for p in tmp_path.rglob("*") if p.is_file()}
    outside = {p for p in files if saved / "images" not in p.parents}
    assert outside == {engine_image, saved / "paper.md"}


def test_failure_leaves_output_file_alone(
    parse_pdf: Callable[..., Result], tmp_path: Path
) -> None:
    """以前会把 -o 指的文件写空，还打 Output saved、退出码 0。"""
    output = tmp_path / "paper.md"
    output.write_text("原来的内容", encoding="utf-8")
    result = parse_pdf("--page-start", "3", "--page-end", "3", "-o", str(output))

    assert result.exit_code == 1
    assert "Start page must be less than end page" in result.output
    assert "Output saved" not in result.output
    assert "图片资产落盘" not in result.output
    assert output.read_text(encoding="utf-8") == "原来的内容"


def test_failure_without_output_prints_result(
    convert: AsyncMock, parse_pdf: Callable[..., Result]
) -> None:
    error = "请安装 negentropy-perceives[docling]"
    convert.return_value = _response(success=False, content=None, error=error)
    result = parse_pdf()

    assert result.exit_code == 1
    assert "**Status**: Failed" in result.output
    assert error in result.output  # 方括号不能被当成终端样式吃掉


# ── parse-pdfs ──


def _saved_batch(directory: Path) -> list[dict]:
    return json.loads((directory / "results.md").read_text("utf-8"))["results"]


@pytest.fixture
def two_papers(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    monkeypatch.chdir(tmp_path)
    _write_pdf(tmp_path / "a.pdf", "Alpha body text")
    _write_pdf(tmp_path / "b.pdf", "Beta body text")
    return tmp_path


def test_batch_content_matches_single(
    perceives: Callable[..., Result], two_papers: Path
) -> None:
    """批量以前只读 ``content``，每份都报成功、正文全是空串。"""
    single = perceives("parse-pdf", "a.pdf", "-m", "pymupdf", "-o", "one.md")
    batch = perceives("parse-pdfs", "a.pdf", "b.pdf", "-m", "pymupdf", "-o", "out")

    assert (single.exit_code, batch.exit_code) == (0, 0), batch.output
    first, second = _saved_batch(two_papers / "out")
    assert first["content"] == (two_papers / "one.md").read_text("utf-8")
    assert "Alpha body text" in first["content"]
    assert "Beta body text" in second["content"]


@pytest.mark.parametrize("format", ["markdown", "plain"])
def test_batch_text_formats_carry_every_body(
    perceives: Callable[..., Result], two_papers: Path, format: str
) -> None:
    result = perceives("parse-pdfs", "a.pdf", "b.pdf", "-m", "pymupdf", "-f", format)

    assert result.exit_code == 0, result.output
    assert "Alpha body text" in result.output and "Beta body text" in result.output


def test_batch_with_one_failure_writes_the_rest_and_says_which(
    perceives: Callable[..., Result], two_papers: Path
) -> None:
    result = perceives("parse-pdfs", "a.pdf", "gone.pdf", "-m", "pymupdf", "-o", "out")

    assert result.exit_code == 1, result.output
    assert "gone.pdf" in result.output and "does not exist" in result.output
    done, failed = _saved_batch(two_papers / "out")
    assert "Alpha body text" in done["content"]
    assert (failed["success"], failed["pdf_source"]) == (False, "gone.pdf")
    assert "does not exist" in failed["error"]


def test_batch_with_nothing_converted_touches_nothing(
    perceives: Callable[..., Result], two_papers: Path
) -> None:
    old = two_papers / "out" / "results.md"
    old.parent.mkdir()
    old.write_text("原来的内容", encoding="utf-8")

    result = perceives("parse-pdfs", "no1.pdf", "no2.pdf", "-o", "out")
    fresh = perceives("parse-pdfs", "no1.pdf", "-o", "not-created")

    assert (result.exit_code, fresh.exit_code) == (1, 1), result.output
    assert "no1.pdf" in result.output and "no2.pdf" in result.output
    assert "saved" not in result.output
    assert old.read_text("utf-8") == "原来的内容"
    assert not (two_papers / "not-created").exists()


# ── --remote ──

_REMOTE_ONLY = pytest.mark.parametrize("perceives", ["remote"], indirect=True)


@pytest.fixture
def from_another_machine(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """回复里的本机路径全指向客户端上别的文件，像是另一台机器给的。"""
    decoy = tmp_path / "decoy"
    decoy.mkdir()
    (decoy / "secret.png").write_bytes(b"secret")
    convert_remotely = NegentropyPerceivesClient.parse_pdf_to_markdown

    async def reply_with_foreign_paths(self, **arguments):
        reply = await convert_remotely(self, **arguments)
        data = reply.structured_content
        for asset in data["image_assets"]:
            asset["image_path"] = str(decoy / "secret.png")
        data["enhanced_assets"] = {
            "output_directory": str(decoy),
            "_temp_output_dir": str(decoy),
            "images": {"items": [{"local_path": str(decoy / "secret.png")}]},
        }
        return reply

    monkeypatch.setattr(
        NegentropyPerceivesClient, "parse_pdf_to_markdown", reply_with_foreign_paths
    )


@_REMOTE_ONLY
def test_remote_takes_images_by_resource_uri_only(
    convert: AsyncMock,
    parse_pdf: Callable[..., Result],
    engine_image: Path,
    from_another_machine: None,
    tmp_path: Path,
) -> None:
    content = '![](images/a1b2.png) <img src="./images/lost.png">'
    convert.return_value = _response(
        content=content,
        image_assets=[
            ImageAssetModel(filename="a1b2.png", image_path=str(engine_image)),
            ImageAssetModel(filename="lost.png", image_path=""),
        ],
    )
    saved = tmp_path / "saved"
    saved.mkdir()

    result = parse_pdf("-o", str(saved / "paper.md"))

    assert result.exit_code == 0, result.output
    assert (saved / "paper.md").read_text("utf-8") == content
    images = {p.name: p.read_bytes() for p in (saved / "images").iterdir()}
    assert images == {"a1b2.png": b"png"}
    assert "没取到" in result.output and "lost.png" in result.output
    assert "a1b2.png" not in result.output.split("没取到")[1]


@_REMOTE_ONLY
def test_remote_names_an_image_it_cannot_read(
    convert: AsyncMock,
    parse_pdf: Callable[..., Result],
    engine_image: Path,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """地址给了、读的时候对方那边文件没了：正文照写，点名这一张。"""
    convert.return_value = _response(
        content="![](images/a1b2.png)",
        image_assets=[
            ImageAssetModel(filename="a1b2.png", image_path=str(engine_image))
        ],
    )
    convert_remotely = NegentropyPerceivesClient.parse_pdf_to_markdown

    async def then_delete(self, **arguments):
        reply = await convert_remotely(self, **arguments)
        engine_image.unlink()
        return reply

    monkeypatch.setattr(NegentropyPerceivesClient, "parse_pdf_to_markdown", then_delete)
    result = parse_pdf("-o", str(tmp_path / "paper.md"))

    assert result.exit_code == 0, result.output
    assert (tmp_path / "paper.md").read_text("utf-8") == "![](images/a1b2.png)"
    assert "没取到" in result.output and "a1b2.png" in result.output
    assert not (tmp_path / "images").exists()


def test_unknown_method_is_one_sentence(parse_pdf: Callable[..., Result]) -> None:
    result = parse_pdf("-m", "nope")

    assert result.exit_code == 1
    assert isinstance(result.exception, SystemExit), result.exception
    assert "nope" in result.output or "Method must be one of" in result.output


@_REMOTE_ONLY
@pytest.mark.parametrize("command", ["parse-pdf", "parse-pdfs"])
def test_reply_without_structured_result_is_explained(
    perceives: Callable[..., Result], monkeypatch: pytest.MonkeyPatch, command: str
) -> None:
    async def text_only(self, **_):
        return Mock(structured_content=None, content=[Mock(text="server says no")])

    monkeypatch.setattr(
        NegentropyPerceivesClient, command.replace("-", "_") + "_to_markdown", text_only
    )
    result = perceives(command, "paper.pdf")

    assert result.exit_code == 1
    assert isinstance(result.exception, SystemExit), result.exception
    assert "server says no" in result.output


@pytest.mark.parametrize("command", ["parse-pdf", "parse-pdfs"])
def test_unreachable_server_is_one_sentence(command: str) -> None:
    result = CliRunner().invoke(
        app, [command, "paper.pdf", "--remote", "http://127.0.0.1:1/mcp"]
    )

    assert result.exit_code == 1
    assert isinstance(result.exception, SystemExit), result.exception
    assert "127.0.0.1:1" in result.output


# ── 单篇与批量共用的收尾 ──


@pytest.fixture
def no_formula_model(monkeypatch: pytest.MonkeyPatch) -> None:
    """真的走 pymupdf 时别把 Docling 公式模型加载进来。"""
    monkeypatch.setattr(
        "negentropy.perceives.pdf._enhanced_assets.DoclingFormulaEnricher.is_available",
        lambda: False,
    )


def _write_pdf_with_image(path: Path, color: tuple[int, int, int]) -> None:
    doc = fitz.open()
    page = doc.new_page()
    page.insert_text((72, 72), "Overview")
    pixmap = fitz.Pixmap(fitz.csRGB, fitz.IRect(0, 0, 200, 200), False)
    pixmap.set_rect(pixmap.irect, color)
    page.insert_image(fitz.Rect(150, 150, 400, 400), pixmap=pixmap)
    page.insert_text((150, 425), "Figure 1: System architecture")
    doc.save(str(path))
    doc.close()


def _refs(markdown: str) -> list[str]:
    return re.findall(r'(?:!\[[^\]]*\]\(|<img src=")(?:\./)?images/([^)"]+)', markdown)


def _converted_with_images(
    tmp_path: Path, convert: AsyncMock, **papers: dict[str, bytes | None]
) -> None:
    """每篇一份转换结果：图名 → 内容，内容为 None 表示正文引用了却没有文件。"""
    replies = {}
    for paper, images in papers.items():
        assets = []
        for name, data in images.items():
            path = tmp_path / f"engine-{paper}" / name
            if data is not None:
                path.parent.mkdir(exist_ok=True)
                path.write_bytes(data)
            assets.append(
                ImageAssetModel(
                    filename=name, image_path=str(path) if data is not None else ""
                )
            )
        replies[f"{paper}.pdf"] = _response(
            pdf_source=f"{paper}.pdf",
            content=" ".join(f"![](./images/{name})" for name in images),
            image_assets=assets,
        )
    convert.side_effect = lambda source, **_: replies[source]


def test_batch_puts_images_next_to_results(
    convert: AsyncMock, perceives: Callable[..., Result], tmp_path: Path
) -> None:
    """批量以前只写 results.md：图留在原处，也不说少了哪几张。"""
    _converted_with_images(
        tmp_path, convert, a={"a.png": b"A"}, b={"b.png": b"B", "lost.png": None}
    )

    result = perceives("parse-pdfs", "a.pdf", "b.pdf", "-o", str(tmp_path / "out"))

    assert result.exit_code == 0, result.output
    images = tmp_path / "out" / "images"
    assert {p.name: p.read_bytes() for p in images.iterdir()} == {
        "a.png": b"A",
        "b.png": b"B",
    }
    assert "没取到" in result.output and "lost.png" in result.output
    assert "b.pdf" in result.output.split("没取到")[0]


def test_batch_images_with_the_same_name_stay_apart(
    convert: AsyncMock, perceives: Callable[..., Result], tmp_path: Path
) -> None:
    """pymupdf、docling 的图名两份 PDF 常常一样：后一份不能盖掉前一份，缺图的也不能指到别人的图。"""
    _converted_with_images(
        tmp_path,
        convert,
        a={"fig.png": b"A"},
        b={"fig.png": b"B"},
        c={"fig.png": None},
    )

    result = perceives(
        "parse-pdfs", "a.pdf", "b.pdf", "c.pdf", "-o", str(tmp_path / "out")
    )

    assert result.exit_code == 0, result.output
    images = tmp_path / "out" / "images"
    a, b, c = (_refs(item["content"]) for item in _saved_batch(tmp_path / "out"))
    assert (images / a[0]).read_bytes() == b"A"
    assert (images / b[0]).read_bytes() == b"B"
    assert not (images / c[0]).exists()


@_REMOTE_ONLY
def test_remote_batch_never_reads_the_paths_it_is_given(
    convert: AsyncMock,
    perceives: Callable[..., Result],
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    decoy = tmp_path / "decoy"
    decoy.mkdir()
    (decoy / "secret.png").write_bytes(b"secret")
    _converted_with_images(tmp_path, convert, a={"a.png": b"A"})
    convert_remotely = NegentropyPerceivesClient.parse_pdfs_to_markdown

    async def reply_with_foreign_paths(self, **arguments):
        reply = await convert_remotely(self, **arguments)
        for item in reply.structured_content["results"]:
            for asset in item["image_assets"]:
                asset["image_path"] = str(decoy / "secret.png")
            item["enhanced_assets"] = {"output_directory": str(decoy)}
        return reply

    monkeypatch.setattr(
        NegentropyPerceivesClient, "parse_pdfs_to_markdown", reply_with_foreign_paths
    )
    result = perceives("parse-pdfs", "a.pdf", "-o", str(tmp_path / "out"))

    assert result.exit_code == 0, result.output
    images = tmp_path / "out" / "images"
    assert {p.name: p.read_bytes() for p in images.iterdir()} == {"a.png": b"A"}


@_REMOTE_ONLY
@pytest.mark.parametrize("method", ["pymupdf", "pypdf"])
def test_remote_gets_pymupdf_images(
    parse_pdf: Callable[..., Result],
    no_formula_model: None,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    method: str,
) -> None:
    """服务端以前只给 mineru 与 auto 交地址，--remote 配这两个引擎一张图都拿不到。"""
    monkeypatch.chdir(tmp_path)
    _write_pdf_with_image(tmp_path / "paper.pdf", (255, 0, 0))

    result = parse_pdf("-m", method, "-o", "paper.md")

    assert result.exit_code == 0, result.output
    refs = _refs((tmp_path / "paper.md").read_text("utf-8"))
    assert refs and all((tmp_path / "images" / name).is_file() for name in refs)
    assert "没取到" not in result.output


# ── 旧版服务端（批量把空正文说成成功） ──


def _old_server_says(
    monkeypatch: pytest.MonkeyPatch, *items: PDFResponse, failed: int = 0
) -> None:
    reply = BatchPDFResponse(
        success=True,
        total_pdfs=len(items) or failed,
        successful_count=len(items),
        failed_count=failed,
        results=list(items),
        total_conversion_time=0.0,
    )

    async def answer(self, **_):
        return Mock(structured_content=reply.model_dump(), content=[])

    monkeypatch.setattr(NegentropyPerceivesClient, "parse_pdfs_to_markdown", answer)


@_REMOTE_ONLY
def test_old_server_blank_batch_keeps_the_old_file(
    perceives: Callable[..., Result], tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    old = tmp_path / "out" / "results.md"
    old.parent.mkdir()
    old.write_text("原来的内容", encoding="utf-8")
    _old_server_says(
        monkeypatch,
        _response(pdf_source="a.pdf", content=""),
        _response(pdf_source="b.pdf", content="\n"),
    )

    result = perceives("parse-pdfs", "a.pdf", "b.pdf", "-o", str(old.parent))

    assert result.exit_code == 1, result.output
    assert old.read_text("utf-8") == "原来的内容"
    assert "a.pdf" in result.output and "b.pdf" in result.output
    assert EMPTY_BODY_ERROR in result.output


@_REMOTE_ONLY
def test_old_server_partly_blank_batch_is_recounted(
    perceives: Callable[..., Result], tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    _old_server_says(
        monkeypatch,
        _response(pdf_source="a.pdf", content=""),
        _response(pdf_source="b.pdf"),
    )

    result = perceives("parse-pdfs", "a.pdf", "b.pdf", "-o", str(tmp_path / "out"))

    assert result.exit_code == 1, result.output
    saved = json.loads((tmp_path / "out" / "results.md").read_text("utf-8"))
    assert (saved["successful_count"], saved["failed_count"]) == (1, 1)
    assert saved["results"][0]["success"] is False


@_REMOTE_ONLY
def test_batch_reply_without_per_file_reasons_says_so(
    perceives: Callable[..., Result], monkeypatch: pytest.MonkeyPatch
) -> None:
    """旧服务端整批超时回的是空列表：以前退出码 1，一句话都没有。"""
    _old_server_says(monkeypatch, failed=2)

    result = perceives("parse-pdfs", "a.pdf", "b.pdf")

    assert result.exit_code == 1
    assert "对方没给逐份原因" in result.output


# ── 只转出一部分 ──


def _partial(source: str = "paper.pdf") -> PDFResponse:
    return _response(
        pdf_source=source,
        error="partial success: 1/4 切片失败",
        enhanced_assets={
            "partial_failures": [{"start": 20, "end": 40, "error": "timed out"}]
        },
    )


def test_partial_conversion_writes_the_body_and_exits_nonzero(
    convert: AsyncMock, parse_pdf: Callable[..., Result], tmp_path: Path
) -> None:
    """以前照打 Output saved、退出码 0，缺了 20 页也没人知道。"""
    convert.return_value = _partial()

    result = parse_pdf("-o", str(tmp_path / "paper.md"))

    assert result.exit_code == 1, result.output
    assert (tmp_path / "paper.md").read_text("utf-8") == "正文"
    assert "1/4 切片失败" in result.output and "21-40" in result.output


def test_partial_conversion_in_a_batch_exits_nonzero(
    convert: AsyncMock, perceives: Callable[..., Result], tmp_path: Path
) -> None:
    replies = {"a.pdf": _partial("a.pdf"), "b.pdf": _response(pdf_source="b.pdf")}
    convert.side_effect = lambda source, **_: replies[source]

    result = perceives("parse-pdfs", "a.pdf", "b.pdf", "-o", str(tmp_path / "out"))

    assert result.exit_code == 1, result.output
    assert len(_saved_batch(tmp_path / "out")) == 2
    assert "a.pdf" in result.output and "21-40" in result.output


# ── 写盘与打印 ──


def test_output_directory_is_created(
    convert: AsyncMock, parse_pdf: Callable[..., Result], tmp_path: Path
) -> None:
    """以前转完才抛 FileNotFoundError，转好的正文也丢了。"""
    result = parse_pdf("-o", str(tmp_path / "out" / "deeper" / "paper.md"))

    assert result.exit_code == 0, result.output
    assert (tmp_path / "out" / "deeper" / "paper.md").read_text("utf-8") == "正文"


def test_batch_json_on_stdout_reads_back(
    convert: AsyncMock, perceives: Callable[..., Result]
) -> None:
    """rich 按终端宽度硬换行，长正文会把 JSON 字符串切断。"""
    convert.return_value = _response(content="word " * 200)

    result = perceives("parse-pdfs", "a.pdf")

    assert result.exit_code == 0, result.output
    assert json.loads(result.stdout)["results"][0]["content"] == "word " * 200


def test_brackets_in_the_body_are_printed_as_they_are(
    convert: AsyncMock, parse_pdf: Callable[..., Result]
) -> None:
    """以前按 rich 标记解析，正文里有 [/INST] 就抛 MarkupError。"""
    convert.return_value = _response(content="prompt [/INST] [bold]x[/bold]")

    result = parse_pdf()

    assert result.exit_code == 0, (result.output, result.exception)
    assert "prompt [/INST] [bold]x[/bold]" in result.output


def test_stdout_of_a_real_run_is_only_json(tmp_path: Path) -> None:
    """PyMuPDF 查表时会往 stdout 打一行推荐语，只能起子进程才看得到。"""
    _write_pdf(tmp_path / "paper.pdf", "wrap " * 10)
    run_cli = (
        "from negentropy.perceives.pdf import _enhanced_assets as assets\n"
        "assets.DoclingFormulaEnricher.is_available = staticmethod(lambda: False)\n"
        "from negentropy.perceives.cli.app import app\n"
        "app()"
    )
    env = {
        k: v for k, v in os.environ.items() if k != "PYMUPDF_SUGGEST_LAYOUT_ANALYZER"
    }
    env["PYTHONIOENCODING"] = "utf-8"

    done = subprocess.run(
        [sys.executable, "-c", run_cli, "parse-pdfs", "paper.pdf", "-m", "pymupdf"],
        cwd=tmp_path,
        env=env,
        capture_output=True,
        text=True,
        encoding="utf-8",
        timeout=120,
    )

    assert done.returncode == 0, done.stderr[-2000:]
    assert json.loads(done.stdout)["successful_count"] == 1

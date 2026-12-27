"""pypdf 兜底路径的真实提取：别处的 pypdf 都是 mock，跨大版本时看不出提取坏没坏。"""

from __future__ import annotations

from pathlib import Path
from unittest.mock import MagicMock

import fitz
import pytest

from negentropy.perceives.pdf.llm.orchestrator import LLMOrchestrator
from negentropy.perceives.pdf.processor import PDFProcessor
from negentropy.perceives.pipeline.models import PreprocessingInput
from negentropy.perceives.pipeline.stages.pdf.preprocessing import PyPDFPreprocessor
from negentropy.perceives.pipeline.stages.pdf.text_extraction import PyPDFTextExtractor


@pytest.mark.asyncio
async def test_pypdf_fallbacks_read_a_real_pdf(tmp_path: Path) -> None:
    """四处兜底都从 fitz 造的三页 PDF 里取到第 2、3 页原文，页数与元数据也对。"""
    pages = ["Alpha page 12.5%", "Beta page (x + y) = 3", "Gamma page end."]
    pdf_path = tmp_path / "sample.pdf"
    doc = fitz.open()
    for text in pages:
        doc.new_page().insert_text((72, 72), text)
    doc.set_metadata({"title": "Fallback Sample", "author": "Tester"})
    doc.save(str(pdf_path))
    doc.close()

    # 流水线：预处理的输出直接交给文本提取；页码从 0 数，含头不含尾
    source = PreprocessingInput(source=str(pdf_path), page_range=(1, 3))
    pre = await PyPDFPreprocessor()._run(source)
    assert pre.success, pre.error
    assert (pre.output.page_count, pre.output.page_range) == (3, (1, 3))
    assert pre.output.metadata["title"] == "Fallback Sample"
    assert pre.output.metadata["author"] == "Tester"
    extracted = await PyPDFTextExtractor()._run(pre.output)
    assert extracted.success, extracted.error
    blocks = [(block.page_number, block.text) for block in extracted.output.blocks]
    assert blocks == [(1, pages[1]), (2, pages[2])]

    processed = await PDFProcessor()._extract_with_pypdf(pdf_path, page_range=(1, 3))
    assert processed["success"], processed.get("error")
    assert processed["text"] == (
        f"<!-- Page 2 -->\n\n{pages[1]}\n\n<!-- Page 3 -->\n\n{pages[2]}"
    )
    assert processed["metadata"]["title"] == "Fallback Sample"

    # 编排器跟别处一样：页码从 0 数，含头不含尾
    orchestrator = LLMOrchestrator(llm_client=MagicMock())
    engine = await orchestrator._run_pypdf(pdf_path, (1, 3))
    assert engine.success, engine.error
    assert engine.content == f"{pages[1]}\n\n{pages[2]}"
    assert engine.metadata["page_count"] == 2

    engine = await orchestrator._run_pymupdf(pdf_path, (1, 2))
    assert engine.success, engine.error
    assert engine.content.strip() == pages[1]

    sampled = orchestrator._quick_scan(pdf_path, (1, 2)).sample_text
    assert sampled.strip() == pages[1]

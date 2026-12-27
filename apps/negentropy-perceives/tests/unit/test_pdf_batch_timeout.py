"""``parse_pdfs_to_markdown`` 的整批超时。"""

from __future__ import annotations

import asyncio

import pytest

from negentropy.perceives.config import settings
from negentropy.perceives.models import PDFResponse
from negentropy.perceives.ops import pdf as pdf_ops


def _takes(monkeypatch: pytest.MonkeyPatch, seconds: float) -> None:
    async def convert(source: str, **_) -> PDFResponse:
        await asyncio.sleep(seconds)
        return PDFResponse(
            success=True,
            pdf_source=source,
            method="auto",
            output_format="markdown",
            content="正文",
            conversion_time=seconds,
        )

    monkeypatch.setattr(pdf_ops, "parse_pdf_to_markdown", convert)


def test_default_budget_grows_with_the_number_of_files(monkeypatch) -> None:
    """每份单独转都没超时，放在一批里也不该超。"""
    # 字段有下限校验，1 秒只能绕过校验塞进去
    monkeypatch.setitem(settings.__dict__, "task_timeout_seconds", 1)
    _takes(monkeypatch, 0.5)

    result = asyncio.run(pdf_ops.parse_pdfs_to_markdown(["a", "b", "c"]))

    assert [r.error for r in result.results] == [None, None, None]


def test_given_timeout_is_shared_and_names_what_never_started(monkeypatch) -> None:
    _takes(monkeypatch, 0.7)

    result = asyncio.run(pdf_ops.parse_pdfs_to_markdown(["a", "b", "c"], timeout=1))

    done, interrupted, never = result.results
    assert done.success and not interrupted.success
    assert "超时" in interrupted.error
    assert never.error == "整批超时，这份没开始"

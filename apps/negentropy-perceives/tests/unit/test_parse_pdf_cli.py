"""``perceives parse-pdf`` 的页码参数。"""

from __future__ import annotations

from unittest.mock import AsyncMock

import click
import pytest
from typer.testing import CliRunner

from negentropy.perceives.cli.app import app
from negentropy.perceives.models import PDFResponse


@pytest.fixture
def convert(monkeypatch: pytest.MonkeyPatch) -> AsyncMock:
    response = PDFResponse(
        success=True,
        pdf_source="paper.pdf",
        method="mineru",
        output_format="markdown",
        content="正文",
        conversion_time=0.0,
    )
    mock = AsyncMock(return_value=response)
    monkeypatch.setattr("negentropy.perceives.ops.pdf.parse_pdf_to_markdown", mock)
    return mock


@pytest.mark.parametrize("option", ["--page-start", "--page-end"])
def test_one_sided_page_range_is_rejected(convert: AsyncMock, option: str) -> None:
    """只给一头时以前会不声不响地转全本。"""
    result = CliRunner().invoke(app, ["parse-pdf", "paper.pdf", option, "1"])

    assert result.exit_code == 2
    output = click.unstyle(result.output)
    assert "--page-start" in output and "--page-end" in output
    convert.assert_not_called()


@pytest.mark.parametrize(
    ("arguments", "expected"),
    [([], None), (["--page-start", "0", "--page-end", "2"], [0, 2])],
)
def test_page_range_is_passed_through(
    convert: AsyncMock, arguments: list[str], expected: list[int] | None
) -> None:
    result = CliRunner().invoke(app, ["parse-pdf", "paper.pdf", *arguments])

    assert result.exit_code == 0, result.output
    assert convert.call_args.kwargs["page_range"] == expected


def test_help_says_end_page_is_exclusive() -> None:
    result = CliRunner().invoke(app, ["parse-pdf", "--help"])
    assert "exclusive" in result.output

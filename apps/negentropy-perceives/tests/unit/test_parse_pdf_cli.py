"""``perceives parse-pdf`` / ``parse-pdfs``：页码参数、存盘、失败时的退出码，本地与 ``--remote`` 各跑一遍。"""

from __future__ import annotations

import json
import logging
import re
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
from negentropy.perceives.models import ImageAssetModel, PDFResponse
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

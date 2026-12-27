"""CLI command: parse-pdfs"""

from __future__ import annotations

import asyncio
from pathlib import Path
from typing import Optional

from ...models import BatchPDFResponse, PDFResponse, fail_if_blank
from .._output import format_result
from .._progress import console
from .parse_pdf import METHOD_HELP, report_partial, save_images

try:
    import typer
except ImportError:
    raise ImportError("CLI dependencies not installed. Install with: uv add typer rich")


def run(
    pdf_sources: list[str] = typer.Argument(
        ..., help="PDF sources (URLs or local file paths)"
    ),
    method: str = typer.Option("auto", "--method", "-m", help=METHOD_HELP),
    output: Optional[str] = typer.Option(
        None, "--output", "-o", help="Output directory path"
    ),
    format: str = typer.Option(
        "json", "--format", "-f", help="Output: json|markdown|plain"
    ),
    output_format: str = typer.Option(
        "markdown", "--pdf-format", help="PDF output format: markdown|text"
    ),
    remote: Optional[str] = typer.Option(
        None, "--remote", help="MCP server URL (remote mode)"
    ),
) -> None:
    """Parse multiple PDF documents into Markdown format."""
    asyncio.run(_run(pdf_sources, method, output, format, output_format, remote))


async def _run(pdf_sources, method, output, format, output_format, remote):
    out_file = Path(output) / "results.md" if output else None
    taken: dict[str, Optional[bytes]] = {}  # 各份共用一个 images/

    def finish(item: PDFResponse, fetched: Optional[dict] = None) -> PDFResponse:
        """跟单篇一样的收尾：判空、落图。"""
        item = fail_if_blank(item)
        if out_file and item.success:
            label = f"{item.pdf_source}："
            save_images(item, str(out_file), fetched, taken=taken, label=label)
        return item

    if remote:
        from ...sdk import NegentropyPerceivesClient
        from .._remote import explain_remote_errors, fetch_images, structured_reply

        with explain_remote_errors(remote):
            async with NegentropyPerceivesClient(base_url=remote) as client:
                reply = await client.parse_pdfs_to_markdown(
                    pdf_sources=pdf_sources,
                    method=method,
                    output_format=output_format,
                )
                result = structured_reply(reply, BatchPDFResponse)
                checked = [fail_if_blank(item) for item in result.results]
                fetched = [
                    await fetch_images(client, item)
                    if out_file and item.success
                    else {}
                    for item in checked
                ]
        items = [finish(item, images) for item, images in zip(checked, fetched)]
    else:
        from ...ops.pdf import parse_pdfs_to_markdown

        result = await parse_pdfs_to_markdown(
            pdf_sources=pdf_sources,
            method=method,
            output_format=output_format,
            # 每份转完就落图：有的引擎下一份会盖掉上一份的图
            on_result=finish,
        )
        items = result.results

    # 成败按过完收尾的结果数，不用对方给的数（旧服务端会把空正文说成成功）
    succeeded = sum(item.success for item in items)
    result = result.model_copy(
        update={
            "results": items,
            "successful_count": succeeded,
            "failed_count": len(items) - succeeded if items else result.failed_count,
        }
    )

    formatted = format_result(result, format=format)
    if out_file is None:
        typer.echo(formatted)
    elif result.successful_count:  # 一份都没转出来就不写，不碰原来的文件
        out_file.parent.mkdir(parents=True, exist_ok=True)
        out_file.write_text(formatted, encoding="utf-8")
        console.print(f"[green]Output saved to {out_file}[/green]")

    for item in items:
        if not item.success:
            typer.secho(
                f"转换失败：{item.pdf_source}：{item.error}", fg="red", err=True
            )
    partial = [report_partial(item, f"{item.pdf_source}：") for item in items]
    if not items and result.failed_count:
        typer.secho(
            f"{result.failed_count} 份失败，对方没给逐份原因", fg="red", err=True
        )
    if result.failed_count or not result.successful_count or any(partial):
        raise typer.Exit(code=1)

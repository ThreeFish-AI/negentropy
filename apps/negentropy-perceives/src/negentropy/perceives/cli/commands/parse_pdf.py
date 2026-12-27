"""CLI command: parse-pdf"""

from __future__ import annotations

import asyncio
from collections.abc import Callable
from pathlib import Path
from typing import Optional, get_args

from ...core.types import PDFMethod
from ...models import PDFResponse
from .._output import format_result
from .._progress import console

try:
    import typer
except ImportError:
    raise ImportError("CLI dependencies not installed. Install with: uv add typer rich")

# parse-pdf 与 parse-pdfs 共用；逗号后带空格，窄终端按词换行
METHOD_HELP = "Extraction method: " + ", ".join(get_args(PDFMethod))


def _copy_image_assets(
    result, output: str, claim: Optional[Callable[[str, bytes], str]] = None
) -> dict[str, str]:
    """将抽取的图片资产统一兜底拷贝到 markdown 输出目录的 ``images/`` 子目录。

    从 result 的所有已知图片来源收集图片实体，拷贝到 ``-o`` 同级 ``images/``，
    使 markdown 中 ``./images/<filename>`` 引用可达。覆盖四类来源：

    1. 传统 ``EnhancedPDFProcessor.output_directory``（上层未透传 ``output_dir`` 时
       即 ``tempfile.mkdtemp('enhanced_pdf_*')`` 临时目录）。
    2. auto/processor 路径 ``enhanced_assets["images"]["items"][].local_path``——
       其图片实体由 image_extraction stage 写入 ``tempfile.mkdtemp('pdf_images_')``
       临时目录；mineru 失败回退等场景下 ``output_directory`` 缺失，此前 CLI 直接
       no-op，导致候选 ``./images/*`` 全部死链。
    3. image_extraction stage 临时目录（若透传到 ``enhanced_assets["_temp_output_dir"]``）。
    4. ``PDFResponse.image_assets``（auto pipeline 路径），目标文件名取
       ``asset.filename`` 以对齐 markdown 引用（详见来源 4 处注释）。

    任一来源命中即拷贝；单图拷贝失败不中断整体落盘。返回 原名→落盘名，
    ``claim`` 用来改名（批量时多份共用一个 ``images/``）。
    """
    import shutil

    from .._remote import IMAGE_SUFFIXES

    ea = getattr(result, "enhanced_assets", None) or {}
    image_exts = IMAGE_SUFFIXES
    images_dst = Path(output).resolve().parent / "images"

    # (源路径, 目标文件名) 二元组：来源 1–3 目标名沿用 basename，来源 4 用
    # asset.filename（见来源 4 注释）。
    src_files: list = []
    seen: set = set()

    def _add_file(p, dest_name: Optional[str] = None) -> None:
        if not p:
            return
        path = Path(str(p))
        # 文件名不可信（来自 PDF 里的引用）：只取最后一段，而且得是图片名
        name = Path(dest_name or path.name).name
        if (
            path.is_file()
            and path.suffix.lower() in image_exts
            and Path(name).suffix.lower() in image_exts
            and str(path) not in seen
        ):
            seen.add(str(path))
            src_files.append((path, name))

    def _add_dir(d) -> None:
        if not d:
            return
        path = Path(str(d))
        if path.is_dir():
            for p in path.iterdir():
                if p.is_file() and p.suffix.lower() in image_exts:
                    _add_file(p)

    # 来源 1：传统 EnhancedPDFProcessor.output_directory
    _add_dir(ea.get("output_directory"))

    # 来源 2：auto/processor 路径 enhanced_assets["images"]（dict 或 list）
    images_meta = ea.get("images")
    if isinstance(images_meta, dict):
        items = images_meta.get("items") or images_meta.get("files") or []
    elif isinstance(images_meta, (list, tuple)):
        items = images_meta
    else:
        items = []
    for it in items:
        if isinstance(it, dict):
            _add_file(it.get("local_path"))
        else:
            _add_file(getattr(it, "local_path", None))

    # 来源 3：image_extraction stage 临时目录（若已透传到 enhanced_assets）
    _add_dir(ea.get("_temp_output_dir"))

    # 来源 4：PDFResponse.image_assets（ImageAssetModel 列表，auto pipeline 路径）。
    # enhanced_assets 在 auto 路径仅含 images_extracted 计数，图片实体路径在本字段。
    # 目标文件名须取 asset.filename 而非 basename(image_path)：markdown 引用由
    # image_ref_normalizer 按 filename 生成 ./images/<filename>；且 auto_batch 跨切片
    # 去重重命名（batch_merge._rename_asset_on_disk）冲突/失败时 filename 会与
    # basename(image_path) 背离，用 basename 复制将致 ./images/* 死链。
    image_assets_field = getattr(result, "image_assets", None) or []
    if isinstance(image_assets_field, (list, tuple)):
        for it in image_assets_field:
            p = getattr(it, "image_path", None) or getattr(it, "local_path", None)
            _add_file(p, getattr(it, "filename", None))

    placed: dict[str, str] = {}
    if not src_files:
        return placed

    images_dst.mkdir(parents=True, exist_ok=True)
    # 同名的以后到的来源为准
    for dest_name, src in {name: path for path, name in src_files}.items():
        try:
            final = claim(dest_name, src.read_bytes()) if claim else dest_name
            shutil.copy2(src, images_dst / final)
            placed[dest_name] = final
        except OSError:
            # 单图拷贝失败不应中断整体输出落盘（如只读源/目标磁盘满/自拷贝
            # SameFileError，其为 OSError 子类）。
            pass
    console.print(f"[dim]图片资产落盘：{len(placed)} 张 -> {images_dst}[/dim]")
    return placed


def _claim_name(
    name: str, data: Optional[bytes], taken: dict[str, Optional[bytes]], own: set[str]
) -> str:
    """名字已被别的 PDF 占了（内容不同）就换一个，别跟本篇其他图撞上。"""
    stem, suffix = Path(name).stem, Path(name).suffix
    final, number = name, 1
    while (final != name and final in own) or (
        final in taken and (data is None or taken[final] != data)
    ):
        number += 1
        final = f"{stem}-{number}{suffix}"
    taken.setdefault(final, data)
    return final


def save_images(
    result: PDFResponse,
    output: str,
    fetched: Optional[dict[str, bytes]] = None,
    *,
    taken: Optional[dict[str, Optional[bytes]]] = None,
    label: str = "",
    expected: bool = True,
) -> None:
    """图落到 ``output`` 旁边的 ``images/``，没落下的点名。单篇、批量共用。

    ``fetched`` 是从远程取回的 名字→内容；None 表示结果来自本机，按路径拷。
    批量时传 ``taken`` 记着名字归谁：撞名的改名并改正文引用，缺图的名字也占住，
    免得指到别的 PDF 的图上。
    """
    from ...markdown.image_ref_normalizer import referenced_image_names
    from ...pipeline.batch_merge import rewrite_image_refs_in_markdown
    from .._remote import write_images

    assets = result.image_assets or []
    referenced = referenced_image_names(result.content or "")
    listed = [Path(asset.filename).name for asset in assets]
    names = [name for name in dict.fromkeys(listed + referenced) if name]

    def claim(name: str, data: Optional[bytes]) -> str:
        return name if taken is None else _claim_name(name, data, taken, set(names))

    if fetched is None:
        placed = _copy_image_assets(result, output, claim)
    else:
        placed = write_images(fetched, output, claim)

    missing = [name for name in names if name not in placed]
    placed |= {name: claim(name, None) for name in missing}
    renamed = {
        old: new for old, new in placed.items() if old != new and old in referenced
    }
    if renamed:
        result.content = rewrite_image_refs_in_markdown(result.content or "", renamed)
    for asset in assets:
        asset.filename = placed.get(asset.filename, asset.filename)
    if missing and expected:
        typer.secho(
            f"{label}这些图没取到，正文里引用它们的地方打不开：{', '.join(missing)}",
            fg="yellow",
            err=True,
        )


def report_partial(result: PDFResponse, label: str = "") -> bool:
    """成功却带着说明，是有切片没转出来：说清缺哪几页。返回有没有缺。"""
    if not (result.success and result.error):
        return False
    failures = (result.enhanced_assets or {}).get("partial_failures") or []
    pages = "、".join(f"第 {f['start'] + 1}-{f['end']} 页" for f in failures)
    missing = f"，缺{pages}" if pages else ""
    typer.secho(f"{label}没有转全：{result.error}{missing}", fg="red", err=True)
    return True


def run(
    pdf_source: str = typer.Argument(..., help="PDF source (URL or local file path)"),
    method: str = typer.Option("auto", "--method", "-m", help=METHOD_HELP),
    output: Optional[str] = typer.Option(
        None, "--output", "-o", help="Output file path"
    ),
    format: str = typer.Option(
        "markdown", "--format", "-f", help="Output: json|markdown|plain"
    ),
    output_format: str = typer.Option(
        "markdown", "--pdf-format", help="PDF output format: markdown|text"
    ),
    no_metadata: bool = typer.Option(
        False, "--no-metadata", help="Exclude PDF metadata"
    ),
    no_images: bool = typer.Option(False, "--no-images", help="Skip image extraction"),
    no_tables: bool = typer.Option(False, "--no-tables", help="Skip table extraction"),
    no_formulas: bool = typer.Option(
        False, "--no-formulas", help="Skip formula extraction"
    ),
    embed_images: bool = typer.Option(
        False, "--embed-images", help="Embed images as base64"
    ),
    page_start: Optional[int] = typer.Option(
        None,
        "--page-start",
        help="Start page (0-indexed); needs --page-end; marker ignores it",
    ),
    page_end: Optional[int] = typer.Option(
        None,
        "--page-end",
        help="End page (0-indexed, exclusive); needs --page-start; marker ignores it",
    ),
    remote: Optional[str] = typer.Option(
        None, "--remote", help="MCP server URL (remote mode)"
    ),
) -> None:
    """Parse a PDF document into structured Markdown."""
    if (page_start is None) != (page_end is None):
        raise typer.BadParameter("--page-start 和 --page-end 要一起给，结束页不算在内")
    page_range = None
    if page_start is not None and page_end is not None:
        page_range = [page_start, page_end]

    asyncio.run(
        _run(
            pdf_source,
            method,
            output,
            format,
            output_format,
            no_metadata,
            no_images,
            no_tables,
            no_formulas,
            embed_images,
            page_range,
            remote,
        )
    )


async def _run(
    pdf_source,
    method,
    output,
    format,
    output_format,
    no_metadata,
    no_images,
    no_tables,
    no_formulas,
    embed_images,
    page_range,
    remote,
):
    fetched: Optional[dict[str, bytes]] = None  # None：结果里的路径是本机的
    if remote:
        from ...sdk import NegentropyPerceivesClient
        from .._remote import explain_remote_errors, fetch_images, structured_reply

        fetched = {}
        with explain_remote_errors(remote):
            async with NegentropyPerceivesClient(base_url=remote) as client:
                reply = await client.parse_pdf_to_markdown(
                    pdf_source=pdf_source,
                    method=method,
                    include_metadata=not no_metadata,
                    page_range=page_range,
                    output_format=output_format,
                    extract_images=not no_images,
                    extract_tables=not no_tables,
                    extract_formulas=not no_formulas,
                    embed_images=embed_images,
                )
                # 回来的是 MCP 结果对象，取出里面的 PDFResponse，后面跟本地走同一段
                result = structured_reply(reply, PDFResponse)
                if output and result.success:
                    fetched = await fetch_images(client, result)
    else:
        from ...ops.pdf import parse_pdf_to_markdown

        result = await parse_pdf_to_markdown(
            pdf_source=pdf_source,
            method=method,
            include_metadata=not no_metadata,
            page_range=page_range,
            output_format=output_format,
            extract_images=not no_images,
            extract_tables=not no_tables,
            extract_formulas=not no_formulas,
            embed_images=embed_images,
        )

    # 写文件前最后一道：空正文不能盖掉原文件（--remote 的旧服务端会说它成功）
    from ...models import fail_if_blank

    result = fail_if_blank(result)
    formatted = format_result(result, format=format)
    if not result.success:
        if output:
            typer.secho(
                f"转换失败，没有写 {output}：{result.error}", fg="red", err=True
            )
        else:
            # 原样打印：rich 会把方括号当样式，还会按终端宽度折行、切断 JSON
            typer.echo(formatted)
        raise typer.Exit(code=1)
    if output:
        Path(output).parent.mkdir(parents=True, exist_ok=True)
        # markdown 文件输出写纯文档内容（result.content），剥离 CLI 展示用的元数据
        # 头尾（``## <source>`` / ``**Status**`` / 末尾 ``### Statistics``）——这些是
        # format_result 的展示 chrome、非文档内容，混入 .md 会污染下游消费（保真度
        # 比对、知识库灌库等）。stdout 与 json/plain 格式仍走 format_result 不变。
        if format == "markdown":
            Path(output).write_text(result.content or "", encoding="utf-8")
        else:
            Path(output).write_text(formatted, encoding="utf-8")
        # 补齐图片资产落盘：传统路径图片写到 EnhancedPDFProcessor.output_directory
        # （可能为临时目录），需拷贝到 -o 同级 images/ 使 ./images/<filename> 引用可达。
        # --remote 时结果里的路径是对方机器上的，只用连接期间按 resource_uri 取回的图。
        save_images(result, output, fetched, expected=not no_images)
        console.print(f"[green]Output saved to {output}[/green]")
    else:
        typer.echo(formatted)
    if report_partial(result):
        raise typer.Exit(code=1)

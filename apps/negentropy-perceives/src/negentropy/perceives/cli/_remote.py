"""``--remote`` 调用的共用处理：出错只说一句原因，图按 resource_uri 取回来。"""

from __future__ import annotations

import base64
import re
from collections.abc import Iterator
from contextlib import contextmanager
from pathlib import Path
from typing import Any, TypeVar

import typer
from pydantic import BaseModel

from ..models import PDFResponse

_Model = TypeVar("_Model", bound=BaseModel)

IMAGE_SUFFIXES = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg", ".bmp"}


@contextmanager
def explain_remote_errors(url: str) -> Iterator[None]:
    """远程调用出什么错都只说一句原因、退出码 1，不甩 traceback。"""
    try:
        yield
    except Exception as exc:
        # pydantic 的报错是多行的，还带一句文档链接
        reason = re.sub(r"For further information visit \S+", "", str(exc))
        reason = " ".join(reason.split()) or type(exc).__name__
        typer.secho(f"远程转换失败（{url}）：{reason}", fg="red", err=True)
        raise typer.Exit(code=1) from None


def structured_reply(reply: Any, model: type[_Model]) -> _Model:
    """取出工具回复里的结构化结果；对方没给就照它回的文字说明。"""
    if not reply.structured_content:
        said = " ".join(str(getattr(c, "text", "")) for c in reply.content or [])
        raise ValueError(f"对方没有回结构化结果：{said[:500] or '（空回复）'}")
    return model.model_validate(reply.structured_content)


async def fetch_images(
    client: Any, response: PDFResponse
) -> tuple[dict[str, bytes], list[str]]:
    """趁连接开着把图取回来，返回（取到的 名字→内容, 没取到的名字）。

    对方给的本机路径一律不读；文件名也不可信，只取最后一段，而且得是图片名。
    """
    from ..markdown.image_ref_normalizer import referenced_image_names

    fetched: dict[str, bytes] = {}
    wanted: list[str] = []
    for asset in response.image_assets or []:
        name = Path(asset.filename).name
        wanted.append(name)
        if name in fetched or not asset.resource_uri:
            continue
        if Path(name).suffix.lower() not in IMAGE_SUFFIXES:
            continue
        try:
            (content,) = await client.read_resource(asset.resource_uri)
            fetched[name] = base64.b64decode(content.blob)
        except Exception as exc:  # 一张取不到不耽误其余的，最后点名
            typer.secho(f"取图失败 {name}：{exc}", fg="yellow", err=True)

    wanted += referenced_image_names(response.content or "")
    return fetched, [n for n in dict.fromkeys(wanted) if n and n not in fetched]


def write_images(images: dict[str, bytes], missing: list[str], output: str) -> None:
    """图写到 ``-o`` 旁边的 ``images/``；没取到的逐个点名。"""
    if images:
        directory = Path(output).resolve().parent / "images"
        directory.mkdir(parents=True, exist_ok=True)
        for name, data in images.items():
            (directory / name).write_bytes(data)
    if missing:
        typer.secho(
            f"这些图没取到，正文里引用它们的地方打不开：{', '.join(missing)}",
            fg="yellow",
            err=True,
        )

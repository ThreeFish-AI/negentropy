"""``--remote`` 调用的共用处理：出错只说一句原因。"""

from __future__ import annotations

import re
from collections.abc import Iterator
from contextlib import contextmanager
from typing import Any, TypeVar

import typer
from pydantic import BaseModel

_Model = TypeVar("_Model", bound=BaseModel)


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

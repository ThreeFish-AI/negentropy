# /// script
# requires-python = ">=3.13,<3.14"
# dependencies = ["orjson>=3.11.6", "pydantic-settings[yaml]>=2.14.2", "structlog>=25.5.0"]
# ///
"""从文件生成 Wiki 静态内容包：文章目录 + 仓库 ``docs/``，不连数据库，也不需要后端的 ``.venv``。

依赖写在文件头，版本锁在 ``export_wiki_files.py.lock``，由 ``scripts/sync-wiki-content.sh`` 用
``uv run --locked --script`` 调起。文章目录的格式与整条发布流程见 ``docs/reference/wiki/deployment.md``。

检查全部做完才动 ``--out``：缺图、图写成引用式、缺标题、没有正文、网址撞车时直接停，上一份内容包原样留着。
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import math
import re
import shutil
import sys
from collections.abc import Iterator
from datetime import UTC, datetime
from pathlib import Path
from types import ModuleType
from typing import Any
from urllib.parse import quote, unquote
from uuid import UUID

SCRIPTS = Path(__file__).resolve().parent
SRC = SCRIPTS.parent / "src"
sys.path[:0] = [str(SCRIPTS), str(SRC)]

from _logging import configure_script_logging  # noqa: E402

from negentropy.config import settings  # noqa: E402
from negentropy.logging import get_logger  # noqa: E402

logger = get_logger("negentropy.scripts.export_wiki_files")


def _load_ingest() -> ModuleType:
    """按路径加载 ``wiki_docs_ingest``。

    走包导入会先执行 ``negentropy/knowledge/__init__.py``，把整个后端（SQLAlchemy、LiteLLM……）带出来，
    而这里锁定的只有十个轻量包。
    """
    path = SRC / "negentropy/knowledge/lifecycle/wiki_docs_ingest.py"
    spec = importlib.util.spec_from_file_location("wiki_docs_ingest", path)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module  # @dataclass 会按模块名回查，得先登记
    spec.loader.exec_module(module)
    return module


ingest = _load_ingest()
DocsPackFragment = ingest.DocsPackFragment

# 代码块（没写结尾的算到文末）和行内代码。里面的 ![alt](src) 是讲语法的例子，不会显示成图。
_CODE_RE = re.compile(
    r"^(?:[ \t>]|[-*+][ \t]|\d+[.)][ \t])*(?P<fence>`{3,}|~{3,})[^\n]*\n(?:.*?^[ \t>]*(?P=fence)[`~]*[ \t]*$|.*\Z)"
    r"|(?<!`)(?P<tick>`+)(?!`)[^\n]*?(?<!`)(?P=tick)(?!`)",
    re.MULTILINE | re.DOTALL,
)
# 要检查的地址：markdown 图、HTML 图，还有指向 /assets/ 的普通链接（点开看大图）。
_IMAGE_RES = (
    re.compile(r"!\[(?:[^\[\]]|\[[^\[\]]*\])*\]\(\s*(<[^>]+>|[^)\s]+)"),
    re.compile(r"<img\b[^>]*?\bsrc=[\"']([^\"']+)", re.IGNORECASE),
    re.compile(r"\]\(\s*(</assets/[^>]+>|/assets/[^)\s]+)"),
)
# 引用式写法的图：![说明][图1]、![图1][]、![图1]，地址在别处的 [图1]: 地址 里。感叹号后面的脚注 ![^1] 不是图。
_REFERENCE_IMAGE_RE = re.compile(
    r"(?<!\\)!\[(?!\^)(?P<alt>(?:[^\[\]]|\[[^\[\]]*\])*)\](?:\[(?P<ref>[^\[\]]*)\]|(?!\())"
)


class PackError(Exception):
    """内容有问题，不能发。"""


# ---------------------------------------------------------------------------
# 文章目录 → publication
# ---------------------------------------------------------------------------


def build_library_pack(root: Path) -> DocsPackFragment:
    """文章目录 → 一个 publication；目录名和文件名就是线上网址。"""
    for name in ("_publication_.json", "graph.json"):
        if not (root / name).is_file():
            raise PackError(f"文章目录里没有 {name}：{root}")
    pub = json.loads((root / "_publication_.json").read_text(encoding="utf-8"))
    if missing := {"id", "name", "slug", "version"} - pub.keys():
        raise PackError(f"_publication_.json 缺 {'、'.join(sorted(missing))}")
    if pub["slug"] != ingest._slug_segment(pub["slug"]):
        raise PackError(f"_publication_.json 的 slug 不能直接当网址用：{pub['slug']}")
    payloads: dict[str, dict[str, Any]] = {}

    def build(folder: Path) -> list[dict[str, Any]]:
        nodes = []
        for path in folder.iterdir():
            if path.name.startswith(".") or path == root / "assets":
                continue
            rel = path.relative_to(root).as_posix()
            if path.is_dir():
                meta = ingest._read_category_json(path)
                position = meta.get("position")
                node = _nav_node(
                    entry_id=ingest._container_id(f"{pub['slug']}/{rel}"),
                    slug=ingest._dir_slug_for(rel),
                    title=meta.get("label") or path.name,
                    description=meta.get("description"),
                    children=build(path),
                )
                if not node["children"]:
                    continue
            elif path.suffix == ".md":
                meta, body = ingest._parse_frontmatter(path.read_text(encoding="utf-8"))
                position = meta.get("sidebar_position")
                payload = _entry_payload(pub["slug"], rel, meta, body)
                if other := payloads.get(payload["entry_id"]):
                    pair = f"{other['entry_slug']}、{payload['entry_slug']}"
                    raise PackError(f"两篇文章的 id 相同，只会剩下一篇：{pair}")
                payloads[payload["entry_id"]] = payload
                node = _nav_node(
                    entry_id=payload["entry_id"],
                    slug=payload["entry_slug"],
                    title=payload["entry_title"],
                    description=meta.get("description"),
                    document_id=payload["document_id"],
                )
            else:
                continue
            nodes.append((_order(path.name, position), node))
        return [node for _, node in sorted(nodes, key=lambda pair: pair[0])]

    nav = build(root)
    if not payloads:
        raise PackError(f"文章目录里一篇文章都没有：{root}")
    items = [
        {
            "id": node["entry_id"],
            "document_id": node["document_id"],
            "entry_slug": node["entry_slug"],
            "entry_title": node["entry_title"],
            "is_index_page": node["is_index_page"],
        }
        for node in _flatten(nav)
    ]
    slug_to_id: dict[str, str] = {}
    for item in items:
        if item["entry_slug"] in slug_to_id:
            raise PackError(f"两篇文章的网址相同，只会剩下一篇：{pub['slug']}/{item['entry_slug']}")
        slug_to_id[item["entry_slug"]] = item["id"]
    return DocsPackFragment(
        publication={
            "id": pub["id"],
            "catalog_id": pub["id"],
            "app_name": "negentropy",
            "publish_mode": "snapshot",
            "name": pub["name"],
            "slug": pub["slug"],
            "description": pub.get("description"),
            "status": "published",
            "theme": pub.get("theme", "docs"),
            "version": pub["version"],
            "published_at": pub.get("published_at"),
            "created_at": None,
            "updated_at": None,
            "entries_count": len(payloads),
        },
        nav_tree={"publication_id": pub["id"], "nav_tree": {"items": nav}},
        entries_index={"items": items, "total": len(items), "slug_to_id": slug_to_id},
        entry_payloads=payloads,
        index_pub={
            "id": pub["id"],
            "version": pub["version"],
            "entry_slug_to_id": slug_to_id,
            "entry_ids": [item["id"] for item in items],
        },
        pub_index_row={"slug": pub["slug"], "id": pub["id"], "version": pub["version"]},
    )


def _entry_payload(pub_slug: str, rel: str, meta: dict[str, Any], body: str) -> dict[str, Any]:
    """一篇文章的 ``entries/<id>.json``。"""
    if not meta.get("title"):
        raise PackError(f"文章没有 title（front matter 写坏了也会这样）：{rel}")
    # 自动算的 id 带上 publication 的 slug：docs/ 也按相对路径算，两边同名的文件会算出同一个 id。
    entry_id = meta.get("id") or ingest._entry_id(f"{pub_slug}/{rel}")
    try:
        entry_id = str(UUID(str(entry_id)))
    except ValueError:
        raise PackError(f"文章的 id 不是 UUID：{rel}（{entry_id}）") from None
    return {
        "entry_id": entry_id,
        "document_id": str(meta.get("document_id") or ingest._document_id(f"{pub_slug}/{rel}")),
        "entry_slug": ingest.doc_slug_for(rel),
        "entry_title": str(meta["title"]),
        "markdown_content": body.removesuffix("\n"),
        "document_filename": meta.get("source_file") or rel.rsplit("/", 1)[-1],
        **{key: meta.get(key) for key in ("author_name", "author_url", "source_url", "published_at")},
    }


def _nav_node(
    *,
    entry_id: str,
    slug: str,
    title: str,
    description: str | None,
    document_id: str | None = None,
    children: list[dict[str, Any]] | None = None,
) -> dict[str, Any]:
    return {
        "entry_id": entry_id,
        "entry_slug": slug,
        "entry_title": title,
        "entry_description": description,
        "is_index_page": False,
        "document_id": document_id,
        "catalog_node_id": None,
        "entry_kind": "DOCUMENT" if document_id else "CONTAINER",
        "children": children or [],
    }


def _order(name: str, position: Any) -> tuple[float, list[Any]]:
    """有序号的按序号排，没有的排最后；序号相同按文件名自然序。"""
    value = ingest._coerce_position(position)
    return (math.inf if value is None else value, ingest._natural_key(name))


def _flatten(nodes: list[dict[str, Any]]) -> Iterator[dict[str, Any]]:
    for node in nodes:
        yield node
        yield from _flatten(node["children"])


# ---------------------------------------------------------------------------
# docs/ → publication，图片跟着站点走
# ---------------------------------------------------------------------------


def build_docs_pack() -> tuple[DocsPackFragment, dict[str, Path]]:
    """``docs/`` 的内容包，和它用到的图（站内地址 → 文件）；正文里的图都改指站内地址。

    ``wiki_docs_ingest`` 把图都指到 GitHub raw，仓库转私有、文件挪个地方，线上的图就 404。
    拼图片地址的只有 ``_github_raw`` 一处，换掉它就能拿到仓库内路径，不用回头从正文里抠网址。
    """
    cfg = settings.knowledge.wiki_docs_sync
    docs_root = ingest.resolve_docs_root(cfg)
    if docs_root is None:
        raise PackError("找不到仓库的 docs/")
    repo = docs_root.resolve().parent
    images: dict[str, Path] = {}
    github_raw = ingest._github_raw

    def bundle(cfg: Any, repo_path: str) -> str:
        source = (repo / unquote(repo_path.partition("?")[0])).resolve()
        if not source.is_relative_to(repo) or not source.is_file():
            return github_raw(cfg, repo_path)  # 留着原地址，由 _broken_images 报出来
        rel = source.relative_to(repo).as_posix()
        images[f"/assets/repo/{rel}"] = source
        return f"/assets/repo/{quote(rel)}"

    ingest._github_raw = bundle
    try:
        pack = ingest.build_docs_pack(cfg)
    finally:
        ingest._github_raw = github_raw
    if pack is None:
        raise PackError("docs/ 里没有能发的文章（目录是空的，或者 wiki_docs_sync 关掉了）")
    return pack, images


# ---------------------------------------------------------------------------
# 图片检查
# ---------------------------------------------------------------------------


def library_images(root: Path) -> dict[str, Path]:
    """文章目录的 ``assets/`` 原样上线：站内地址 → 文件。点开头的文件和目录不收，里面不是给人看的。

    按磁盘上的真名登记，不用 ``is_file()`` 现查：macOS 不分大小写，``Fig.png`` 查得到 ``fig.png``，上线后却是 404。
    """
    files = (path.relative_to(root) for path in (root / "assets").rglob("*") if path.is_file())
    return {f"/{rel.as_posix()}": root / rel for rel in files if not any(part.startswith(".") for part in rel.parts)}


def _broken_images(pack: DocsPackFragment, images: dict[str, Path]) -> list[str]:
    """上线后打不开的图，一行一处。外链的图不管，但指回本仓库的不算外链：仓库转私有就全没了。"""
    cfg = settings.knowledge.wiki_docs_sync
    repo = f"{re.escape(cfg.github_owner)}/{re.escape(cfg.github_repo)}"
    own_repo = re.compile(
        rf"https://(raw\.githubusercontent\.com/{repo}|github\.com/{repo}/(raw|blob))/", re.IGNORECASE
    )
    broken = []
    for payload in pack.entry_payloads.values():
        text = _CODE_RE.sub("", payload["markdown_content"])
        for url in dict.fromkeys(found.strip("<>") for pattern in _IMAGE_RES for found in pattern.findall(text)):
            external = ingest._is_external(url) and not own_repo.match(url)
            if not external and unquote(url) not in images:
                broken.append(f"{pack.publication['slug']}/{payload['entry_slug']} → {url}")
    return broken


def _reference_images(pack: DocsPackFragment) -> list[str]:
    """引用式写法的图，一行一处。

    地址不跟图写在一起，``_broken_images`` 查不到；写在 ``docs/`` 里的，``wiki_docs_ingest`` 还会把它改成网页链接。
    """
    found = []
    for payload in pack.entry_payloads.values():
        text = _CODE_RE.sub("", payload["markdown_content"])
        defined = {match["id"].casefold() for match in ingest._REF_DEF_RE.finditer(text)}
        for image in _REFERENCE_IMAGE_RE.finditer(text):
            if image["ref"] is not None or image["alt"].casefold() in defined:
                found.append(f"{pack.publication['slug']}/{payload['entry_slug']} → {image[0]}")
    return found


# ---------------------------------------------------------------------------
# 落盘
# ---------------------------------------------------------------------------


def write_pack(out: Path, packs: list[DocsPackFragment], images: dict[str, Path]) -> None:
    """覆盖 ``out``。前端见到 ``index.json`` 才认这份内容包，所以先删它、最后写它。"""

    def write(rel: str, payload: Any) -> None:
        target = out / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(json.dumps(payload, ensure_ascii=False, default=str), encoding="utf-8")

    for name in ("index.json", "publications.json"):
        (out / name).unlink(missing_ok=True)
    for name in ("entries", "publications", "assets"):
        shutil.rmtree(out / name, ignore_errors=True)

    for url, source in images.items():
        target = out / url.lstrip("/")
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, target)
    for pack in packs:
        base = f"publications/{pack.publication['slug']}"
        write(f"{base}/publication.json", pack.publication)
        write(f"{base}/nav-tree.json", pack.nav_tree)
        write(f"{base}/entries-index.json", pack.entries_index)
        for entry_id, payload in pack.entry_payloads.items():
            write(f"entries/{entry_id}.json", payload)
    write("publications.json", {"items": [pack.publication for pack in packs], "total": len(packs)})
    write(
        "index.json",
        {
            "schema_version": 1,
            "generated_at": datetime.now(UTC).isoformat(),
            "exporter_version": "wiki-files-0.1",
            "publications": [pack.pub_index_row for pack in packs],
            "pubs": {pack.publication["slug"]: pack.index_pub for pack in packs},
        },
    )


def export(library: Path, out: Path) -> dict[str, int]:
    """生成内容包，返回各 publication 的文章数和图片数。"""
    articles = build_library_pack(library)
    docs, docs_images = build_docs_pack()
    packs = [articles, docs]
    # 前端遇到空正文会显示一张占位页；网址还在，跟线上比对也看不出少了内容。
    if empty := [
        f"{pack.publication['slug']}/{payload['entry_slug']}"
        for pack in packs
        for payload in pack.entry_payloads.values()
        if not payload["markdown_content"].strip()
    ]:
        raise PackError(f"{len(empty)} 篇文章没有正文：\n" + "\n".join(empty))
    if unchecked := [line for pack in packs for line in _reference_images(pack)]:
        raise PackError(
            f"{len(unchecked)} 处图片用了引用式写法，查不了缺图，改成行内写法 ![说明](地址)：\n" + "\n".join(unchecked)
        )
    images = library_images(library) | docs_images
    if broken := [line for pack in packs for line in _broken_images(pack, images)]:
        raise PackError(f"{len(broken)} 处图片上线后打不开：\n" + "\n".join(broken))
    write_pack(out, packs, images)
    shutil.copyfile(library / "graph.json", out / f"publications/{articles.publication['slug']}/graph.json")
    return {pack.publication["slug"]: len(pack.entry_payloads) for pack in packs} | {"images": len(images)}


def main() -> None:
    parser = argparse.ArgumentParser(description="从文章目录和仓库 docs/ 生成 Wiki 静态内容包")
    parser.add_argument("--library", type=Path, required=True, help="文章目录")
    parser.add_argument("--out", type=Path, required=True, help="内容包写到哪里")
    args = parser.parse_args()

    configure_script_logging()
    try:
        summary = export(args.library.resolve(), args.out.resolve())
    except PackError as exc:
        # 用 logger 不用 print：stderr 已被接管成 INFO 级，NE_LOG_LEVEL=WARNING 时会变成一声不吭地失败。
        logger.error(str(exc))
        sys.exit(1)
    logger.info("wiki_files_export_done", **summary, out_dir=str(args.out))


if __name__ == "__main__":
    main()

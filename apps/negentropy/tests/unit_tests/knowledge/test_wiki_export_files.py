"""``scripts/export_wiki_files.py`` 单测：文章目录 + docs/ → 内容包，不连库、不联网。

覆盖：同目录排序 / 图片路径里有空格和中文 / 坏图和引用式写法点名且不动旧内容 / 代码里的图片示例不误报 /
图片不许越出仓库 / 会让文章悄悄丢掉的几种写法 / 重跑清掉旧文件。
"""

from __future__ import annotations

import importlib.util
import json
import re
import sys
from pathlib import Path
from types import ModuleType, SimpleNamespace
from urllib.parse import unquote

import pytest

from negentropy.config.knowledge import WikiDocsSyncSettings

SCRIPT = Path(__file__).resolve().parents[3] / "scripts/export_wiki_files.py"


@pytest.fixture(scope="module")
def exporter() -> ModuleType:
    """按路径加载脚本。它会往 ``sys.path`` 里加目录，加载完还原，不影响别的测试。"""
    spec = importlib.util.spec_from_file_location("export_wiki_files", SCRIPT)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    saved = sys.path[:]
    try:
        spec.loader.exec_module(module)
    finally:
        sys.path[:] = saved
    return module


class World:
    """一个迷你仓库（``repo/docs``）加一个文章目录（``library``）。"""

    def __init__(self, root: Path, exporter: ModuleType) -> None:
        self.root, self.exporter = root, exporter
        self.library, self.out = root / "library", root / "content"
        self.doc("README.md", "# 手册\n")
        self.write(
            "library/_publication_.json", json.dumps({"id": "p-1", "name": "Wiki", "slug": "wiki", "version": 3})
        )
        self.write("library/graph.json", "{}")
        self.article("paper/base.md", title="基准文章")

    def write(self, rel: str, content: str | bytes = b"png") -> Path:
        path = self.root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(content.encode() if isinstance(content, str) else content)
        return path

    def doc(self, rel: str, text: str) -> Path:
        return self.write(f"repo/docs/{rel}", text)

    def article(self, rel: str, body: str = "正文\n", **meta: object) -> Path:
        # JSON 的值都是合法 YAML，省得在测试里处理引号。
        front = "".join(f"{key}: {json.dumps(value, ensure_ascii=False)}\n" for key, value in meta.items())
        return self.write(f"library/{rel}", f"---\n{front}---\n{body}")

    def export(self) -> dict[str, int]:
        return self.exporter.export(self.library, self.out)

    def export_error(self) -> str:
        with pytest.raises(self.exporter.PackError) as caught:
            self.export()
        return str(caught.value)

    def read(self, rel: str) -> dict:
        return json.loads((self.out / rel).read_text(encoding="utf-8"))

    def markdown(self, pub: str, slug: str) -> str:
        entry_id = self.read("index.json")["pubs"][pub]["entry_slug_to_id"][slug]
        return self.read(f"entries/{entry_id}.json")["markdown_content"]

    def files(self) -> dict[str, bytes]:
        return {p.relative_to(self.out).as_posix(): p.read_bytes() for p in self.out.rglob("*") if p.is_file()}


@pytest.fixture
def world(tmp_path: Path, exporter: ModuleType, monkeypatch: pytest.MonkeyPatch) -> World:
    cfg = WikiDocsSyncSettings(docs_root=str(tmp_path / "repo/docs"))
    monkeypatch.setattr(exporter, "settings", SimpleNamespace(knowledge=SimpleNamespace(wiki_docs_sync=cfg)))
    return World(tmp_path, exporter)


# ---------------------------------------------------------------------------
# 排序
# ---------------------------------------------------------------------------


def test_siblings_follow_position_and_unnumbered_go_last(world: World) -> None:
    """文章和子目录混排：有序号的按序号；没有的排最后，彼此按文件名自然序（9 在 10 前面）。"""
    world.article("paper/z-first.md", title="一", sidebar_position=1)
    world.article("paper/middle/x.md", title="子目录里的")
    world.write("library/paper/middle/_category_.json", json.dumps({"label": "中间", "position": 1.5}))
    world.article("paper/a-second.md", title="二", sidebar_position=2)
    world.article("paper/10-late.md", title="没有序号")
    world.article("paper/9-early.md", title="没有序号")

    world.export()

    paper = world.read("publications/wiki/nav-tree.json")["nav_tree"]["items"][0]
    assert [node["entry_slug"].removeprefix("paper/") for node in paper["children"]] == [
        "z-first",
        "middle",
        "a-second",
        "9-early",
        "10-late",
        "base",
    ]


# ---------------------------------------------------------------------------
# 图片
# ---------------------------------------------------------------------------


def test_docs_image_with_spaces_and_chinese_ships_with_site(world: World) -> None:
    """地址要编码过：markdown 遇到空格就断，这张图会变成一行字。"""
    world.write("repo/docs/concepts/图 片/架构 图.png", b"diagram")
    world.doc("concepts/010-a.md", "# A\n\n![架构](<./图 片/架构 图.png>)\n")

    world.export()

    match = re.search(r"!\[架构\]\((/assets/repo/[!-~]+)\)", world.markdown("negentropy", "concepts/010-a"))
    assert match, world.markdown("negentropy", "concepts/010-a")
    assert (world.out / unquote(match[1]).lstrip("/")).read_bytes() == b"diagram"


@pytest.mark.parametrize("url", ["/assets/图%20片/封面%201.png", "</assets/图 片/封面 1.png>"])
def test_article_image_with_spaces_and_chinese_is_found(world: World, url: str) -> None:
    world.write("library/assets/图 片/封面 1.png", b"cover")
    world.article("paper/a.md", f"![封面]({url})\n", title="A")

    world.export()

    assert (world.out / "assets/图 片/封面 1.png").read_bytes() == b"cover"


@pytest.mark.parametrize(
    "body",
    [
        "![少了](/assets/none.png)",
        '![带标题](/assets/none.png "标题")',
        "[点开看大图](/assets/none.png)",
        '<img width="80" src="/assets/none.png">',
        "```\n一\n```\n\n![两段代码块中间](/assets/none.png)\n\n```\n二\n```",
        "`a` ![两段行内代码中间](/assets/none.png) `b`",
        "![相对路径](./none.png)",
        "![指回仓库](https://raw.githubusercontent.com/ThreeFish-AI/negentropy/master/docs/none.png)",
        '<img src="https://github.com/ThreeFish-AI/negentropy/blob/master/docs/none.png?raw=true">',
    ],
)
def test_broken_article_image_is_named(world: World, body: str) -> None:
    """说得出是哪个网址的哪张图。"""
    world.article("paper/a.md", body + "\n", title="A")

    message = world.export_error()

    assert "wiki/paper/a → " in message
    assert "none.png" in message


@pytest.mark.parametrize("image", ["![说明][图1]", "![图1][]", "![图1]", "![外[层]][图1]"])
def test_reference_style_image_is_named(world: World, image: str) -> None:
    """地址写在别处，缺图查不到；写在 ``docs/`` 里，地址还会被改成 GitHub 的网页。这里的图是在的，也一样要停。"""
    world.write("library/assets/a.png")
    world.write("repo/docs/concepts/a.png")
    world.article("paper/a.md", f"{image}\n\n[图1]: /assets/a.png\n", title="A")
    world.doc("concepts/010-a.md", f"# A\n\n{image}\n\n[图1]: ./a.png\n")

    message = world.export_error()

    assert "改成行内写法 ![说明](地址)" in message
    assert message.splitlines()[1:] == [f"wiki/paper/a → {image}", f"negentropy/concepts/010-a → {image}"]


def test_image_name_must_match_case(world: World) -> None:
    """macOS 上 Fig.png 能打开 fig.png，GitHub Pages 上不行。"""
    world.write("library/assets/fig.png")
    world.article("paper/a.md", "![图](/assets/Fig.png)\n", title="A")

    assert "/assets/Fig.png" in world.export_error()


def test_hidden_files_in_assets_stay_home(world: World) -> None:
    """``assets/`` 整个目录原样上线，编辑器和 git 留在里面的东西不能跟着公开。"""
    for name in ("图/a.png", ".DS_Store", ".git/config", "图/.thumbs/a.png"):
        world.write(f"library/assets/{name}")

    world.export()

    assert [name for name in world.files() if name.startswith("assets/")] == ["assets/图/a.png"]


@pytest.mark.parametrize(
    "body",
    [
        "语法是 `![alt](src)`",
        "```md\n![alt](src)\n```",
        "1. 列表里\n\n   ~~~\n   ![alt](src)\n   ~~~",
        "- ```\n  ![alt](src)\n  ```",
        "> ```\n> ![alt](src)\n> ```",
        "```\n没写结尾的代码块\n![alt](src)",
        "![外链](https://example.com/a.png)",
        "![徽章](https://github.com/ThreeFish-AI/negentropy/actions/workflows/ci.yml/badge.svg)",
        "![内嵌](data:image/png;base64,AAAA)",
        "引用式的例子 `![说明][图1]`\n\n[图1]: https://example.com",
        "[引用式的链接][官网]，不是图\n\n[官网]: https://example.com",
        "太快了![^1]\n\n[^1]: 感叹号后面跟着脚注",
        "转义过的 \\![说明][图1]，方括号里没有对应地址的 ![图2]\n\n[图1]: https://example.com",
    ],
)
def test_syntax_samples_and_external_images_pass(world: World, body: str) -> None:
    world.article("paper/a.md", body + "\n", title="A")
    world.doc("concepts/010-a.md", f"# A\n\n{body}\n")

    assert world.export()["wiki"] == 2


@pytest.mark.parametrize("url", ["%2e%2e/%2e%2e/%2e%2e/secret.png", "./link.png"])
def test_docs_image_cannot_reach_outside_repo(world: World, url: str) -> None:
    """仓库外面的文件不能借着图片地址或符号链接发出去。"""
    secret = world.write("secret.png", b"secret")
    world.doc("concepts/010-a.md", f"# A\n\n![x]({url})\n")
    (world.root / "repo/docs/concepts/link.png").symlink_to(secret)

    assert "negentropy/concepts/010-a → " in world.export_error()
    assert not world.out.exists()


# ---------------------------------------------------------------------------
# 会让文章悄悄丢掉的写法
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    ("articles", "expected"),
    [
        ({"paper/a.md": '---\ntitle: "少了半边引号\n---\n正文\n'}, ["paper/a.md"]),
        ({"paper/a.md": "没有 front matter\n"}, ["paper/a.md"]),
        ({"paper/a.md": "---\ntitle: A\nid: ../../x\n---\n正文\n"}, ["paper/a.md", "../../x"]),
        (dict.fromkeys(["paper/深入.md", "paper/理解.md"], "---\ntitle: A\n---\n正文\n"), ["wiki/paper/untitled"]),
        (
            dict.fromkeys(
                ["paper/a.md", "paper/b.md"], "---\ntitle: A\nid: 8f7c1e9a-0000-4000-8000-000000000001\n---\n正文\n"
            ),
            ["paper/a", "paper/b"],
        ),
    ],
    ids=["front matter 写坏", "没有标题", "id 不是 UUID", "网址撞车", "id 撞车"],
)
def test_article_that_would_be_lost_is_named(world: World, articles: dict[str, str], expected: list[str]) -> None:
    for rel, text in articles.items():
        world.write(f"library/{rel}", text)

    message = world.export_error()

    assert all(word in message for word in expected), message


@pytest.mark.parametrize("name", ["_publication_.json", "graph.json", "paper/base.md"])
def test_incomplete_library_is_rejected(world: World, name: str) -> None:
    """少了 graph.json，图谱页会一声不响地变空；一篇文章都没有，整个栏目会消失。"""
    (world.library / name).unlink()

    assert str(world.library) in world.export_error()


def test_pages_without_body_are_named(world: World) -> None:
    """前端会显示一张占位页，网址还在，跟线上比对看不出来；两个来源的都要点名。"""
    world.article("paper/a.md", "\n \n", title="A")
    world.doc("concepts/010-a.md", "---\ntitle: A\n---\n")

    message = world.export_error()

    assert "wiki/paper/a" in message
    assert "negentropy/concepts/010-a" in message
    assert "wiki/paper/base" not in message


def test_publication_slug_cannot_escape_output(world: World) -> None:
    world.write("library/_publication_.json", json.dumps({"id": "p", "name": "W", "slug": "../x", "version": 1}))

    assert "../x" in world.export_error()


def test_same_path_in_both_sources_keeps_both_pages(world: World) -> None:
    """两边都按相对路径算 id，同名的文章不能互相盖掉。"""
    world.doc("concepts/010-a.md", "# 来自 docs\n")
    world.article("concepts/010-a.md", "来自文章目录\n", title="A")

    world.export()

    assert "来自 docs" in world.markdown("negentropy", "concepts/010-a")
    assert "来自文章目录" in world.markdown("wiki", "concepts/010-a")


# ---------------------------------------------------------------------------
# 落盘
# ---------------------------------------------------------------------------


def test_failed_export_leaves_previous_content_alone(world: World) -> None:
    world.export()
    before = world.files()

    world.doc("concepts/010-a.md", "# A\n\n![x](./none.png)\n")
    world.export_error()

    assert world.files() == before


def test_rerun_drops_what_is_gone(world: World) -> None:
    image = world.write("library/assets/old.png")
    article = world.article("paper/old.md", "![旧图](/assets/old.png)\n", title="旧文章")
    world.export()
    image.unlink()
    article.unlink()

    world.export()

    assert not [name for name, content in world.files().items() if "old" in name or "旧文章".encode() in content]

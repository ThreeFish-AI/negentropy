"""``scripts/publish-wiki-pages.sh`` 测试：不该发的停在推送之前并点名，该发的原样推上去。

真脚本、真 git、真导出脚本；仓库和站点仓库都是临时目录里的，不连库、不联网、不真的构建。
``uv`` / ``pnpm`` / ``gh`` 是假的（见 ``FAKE_TOOLS``）。假 ``uv`` 用当前解释器跑导出脚本，
但只许它 import 锁文件里有的包：后端的 ``.venv`` 什么都有，缺依赖在这里要能看出来。
"""

from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import sys
import textwrap
import threading
from base64 import b64encode
from collections.abc import Iterator
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

import pytest

from negentropy.config.knowledge import WikiDocsSyncSettings

REPO = Path(__file__).resolve().parents[5]
SRC = "apps/negentropy/src/negentropy"
COPIED = [
    "scripts/build-wiki-local.sh",
    "scripts/cli.sh",
    "scripts/publish-wiki-pages.sh",
    "scripts/sync-wiki-content.sh",
    "apps/negentropy/scripts/_logging.py",
    "apps/negentropy/scripts/export_wiki_files.py",
    "apps/negentropy/scripts/export_wiki_files.py.lock",
    f"{SRC}/__init__.py",
    f"{SRC}/config",
    f"{SRC}/logging",
    # 带上包的 __init__：谁把按路径加载改回包导入，它就会去拉整个后端，在这里当场失败。
    f"{SRC}/knowledge/__init__.py",
    f"{SRC}/knowledge/lifecycle/__init__.py",
    f"{SRC}/knowledge/lifecycle/wiki_docs_ingest.py",
]
TOKEN = "fake-token"
BASIC_AUTH = b64encode(f"x-access-token:{TOKEN}".encode()).decode()
PLAN = "230-customer-domain-long-memory-2027-planning.md"  # 默认不发的那篇规划草案
DRAFT = "echo '# 草稿' > docs/research/draft.md"
PREVIEW = f"{DRAFT} && bash scripts/build-wiki-local.sh"
REBUILD = "pnpm --filter negentropy-wiki build"  # cli.sh build 没带文章目录时：content/ 不动，只重建 out/

FAKE_TOOLS = '''
import json, os, pathlib, runpy, shutil, subprocess, sys, tomllib

tool, args = sys.argv[1], sys.argv[2:]
home = pathlib.Path(os.environ["HOME"])
with open(os.environ["CALLS"], "a") as calls:
    print(tool, *args, file=calls)


def write(path):
    """真工具会在这里留下文件。"""
    path.mkdir(parents=True, exist_ok=True)
    (path / "written").touch()


def uv():
    write(pathlib.Path(os.environ.get("UV_CACHE_DIR", home / ".cache/uv")))
    if "NO_PYTHON" in os.environ and "--script" in args:  # 本机没有合适的 Python，uv 会下载一份
        write(pathlib.Path(os.environ.get("UV_PYTHON_INSTALL_DIR", home / ".local/share/uv/python")))
    if args[:2] == ["python", "find"]:
        sys.exit("NO_PYTHON" in os.environ)
    if args[:3] == ["run", "negentropy", "serve"]:  # 后端：界面上点「发布」，就带着自己的环境拉起其中一个脚本
        for script in ("publish-wiki-pages.sh", "build-wiki-local.sh"):
            subprocess.run(["bash", f"scripts/{script}"], cwd="../..")
        sys.exit(1)
    assert args[:3] == ["run", "--locked", "--script"], args
    script = args[3]
    renamed = {"python-dotenv": "dotenv", "pyyaml": "yaml"}
    packages = [p["name"] for p in tomllib.loads(pathlib.Path(script + ".lock").read_text())["package"]]
    allowed = {renamed.get(name, name.replace("-", "_")) for name in packages} | {"_yaml", "_logging", "negentropy"}

    class OnlyLocked:
        def find_spec(self, name, path=None, target=None):
            stdlib = name in sys.stdlib_module_names or name.startswith("_sysconfigdata")  # 后者是构建时生成的
            if path is None and not stdlib and name not in allowed:
                raise ModuleNotFoundError(f"锁文件里没有 {name}", name=name)

    sys.meta_path.insert(0, OnlyLocked())
    sys.argv = args[3:]
    runpy.run_path(script, run_name="__main__")


def pnpm():
    assert args == ["--filter", "negentropy-wiki", "build"], args
    if os.environ.get("NEXT_TELEMETRY_DISABLED") != "1":
        write(home / "Library/Preferences/nextjs-nodejs")
    # next.config.ts 只在 production 时导出静态站点；别的值一样构建成功，只是不写 out/
    if os.environ.get("NODE_ENV", "production") != "production" or "NO_EXPORT" in os.environ:
        return
    wiki = pathlib.Path("apps/negentropy-wiki")
    content, out = wiki / (os.environ.get("WIKI_CONTENT_DIR") or "content"), wiki / "out"
    shutil.rmtree(out, ignore_errors=True)
    shutil.copytree(content / "assets", out / "assets")
    (out / "index.html").write_text("首页")
    for pub, index in json.loads((content / "index.json").read_text())["pubs"].items():
        for slug, entry_id in index["entry_slug_to_id"].items():
            entry = content / "entries" / f"{entry_id}.json"
            (out / pub / slug).mkdir(parents=True, exist_ok=True)
            (out / pub / slug / "index.html").write_text(entry.read_text() if entry.exists() else slug)


def gh():
    write(pathlib.Path(os.environ.get("XDG_STATE_HOME", home / ".local/state")) / "gh")
    print("fake-token")


{"uv": uv, "pnpm": pnpm, "gh": gh}[tool]()
'''


def git(cwd: Path, *args: object) -> str:
    env = {"PATH": os.environ["PATH"], "HOME": str(cwd), "GIT_CONFIG_GLOBAL": os.devnull, "GIT_CONFIG_NOSYSTEM": "1"}
    env["GIT_TEMPLATE_DIR"] = ""  # 不要自带的 hooks 样例，每条测试少抄几十个文件
    identity = ["-c", "user.name=t", "-c", "user.email=t@example.com", "-c", "core.quotePath=false"]
    return subprocess.run(
        ["git", *identity, *map(str, args)], cwd=cwd, env=env, capture_output=True, encoding="utf-8", check=True
    ).stdout


def documented(doc: str, heading: str) -> str:
    """文档里这个标题下面的第一个命令块，拿来原样跑。"""
    text = (REPO / "docs/reference/wiki" / doc).read_text(encoding="utf-8")
    block = re.search(re.escape(heading) + r".*?```bash\n(.*?)```", text, re.DOTALL)
    assert block, f"{doc} 里找不到：{heading}"
    return textwrap.dedent(block[1])


def tree(root: Path) -> dict[str, bytes]:
    return {
        p.relative_to(root).as_posix(): p.read_bytes()
        for p in root.rglob("*")
        if p.is_file() and ".git" not in p.relative_to(root).parts
    }


class World:
    """临时目录里的整套现场：仓库、它的远端、文章目录、站点仓库、HOME。"""

    def __init__(self, root: Path, tools: Path) -> None:
        self.root, self.tools = root, tools
        self.repo, self.library, self.home = root / "repo", root / "library", root / "home"
        self.pages, self.calls = root / "pages.git", root / "calls.txt"
        self.out, self.rehearsed = self.repo / "apps/negentropy-wiki/out", self.repo / ".temp/wiki-pages-rehearsed"
        self.path = f"{root}/bin:{tools}:{Path(shutil.which('git') or '').parent}:/usr/bin:/bin"

    def write(self, rel: str, content: str | bytes) -> Path:
        path = self.root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(content.encode() if isinstance(content, str) else content)
        return path

    def meanwhile(self, tool: str, command: str) -> None:
        """脚本第一次叫到 ``tool`` 时，先在仓库里跑 ``command``：有人正好在同一份克隆里做别的事。"""
        real = shutil.which(tool, path=self.path)
        once = f'if mkdir "$0.called" 2>/dev/null; then (cd "{self.repo}" && {command}) >&2; fi'
        shim = f'#!/bin/bash\n{once}\nexec {real} "$@"\n'
        self.write(f"bin/{tool}", shim).chmod(0o755)

    def commit(self, message: str, *, push: bool = False) -> None:
        git(self.repo, "add", "-A")
        git(self.repo, "commit", "-q", "-m", message)
        if push:
            git(self.repo, "push", "-q", "origin", "master")

    def publish(self, **env: object) -> subprocess.CompletedProcess[str]:
        """默认演练。"""
        return self.run(self.repo / "scripts/publish-wiki-pages.sh", cwd=self.root, **env)

    def push(self, **env: object) -> subprocess.CompletedProcess[str]:
        """推演练过的那一份。"""
        return self.publish(**{"WIKI_PAGES_OUT_DIR": self.rehearsed, "WIKI_PAGES_DRY_RUN": None} | env)

    def rehearse_by_hand(self) -> dict[str, bytes]:
        """只测推送时，省得真演练一遍：线上的站点去掉一页、加上一页，放到演练完该在的地方。"""
        shutil.copytree(self.root / "site", self.rehearsed, ignore=shutil.ignore_patterns(".git", "CNAME", "old"))
        self.write("repo/.temp/wiki-pages-rehearsed/wiki/paper/new/index.html", "演练过的")
        return tree(self.rehearsed)

    def run(self, *bash_args: object, cwd: Path | None = None, **env: object) -> subprocess.CompletedProcess[str]:
        """默认在仓库根目录跑；变量传 ``None`` 表示不设。"""
        merged = {
            "HOME": self.home,
            "PATH": self.path,
            "LANG": "C.UTF-8",
            "CALLS": self.calls,
            "GIT_CONFIG_GLOBAL": self.root / "gitconfig",
            "GIT_CONFIG_NOSYSTEM": "1",
            "GIT_TERMINAL_PROMPT": "0",
            "GIT_ALLOW_PROTOCOL": "file:http",  # 只有本地目录和 127.0.0.1；哪条测试没改写地址，当场报错，连不到真站点
            "WIKI_LIBRARY_DIR": self.library,
            "WIKI_PAGES_REPO": f"file://{self.pages}",
            "WIKI_PAGES_REMOVED_OK": self.root / "removed-ok.txt",
            "WIKI_PAGES_DRY_RUN": "1",
        } | env
        return subprocess.run(
            ["bash", *map(str, bash_args)],
            cwd=cwd or self.repo,
            env={key: str(value) for key, value in merged.items() if value is not None},
            stdin=subprocess.DEVNULL,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            encoding="utf-8",
            errors="replace",
            timeout=60,
        )

    def tools_called(self) -> set[str]:
        return {line.split()[0] for line in self.calls.read_text().splitlines()} if self.calls.exists() else set()

    def refs(self) -> dict[str, str]:
        lines = git(self.pages, "for-each-ref", "--format=%(refname:short) %(objectname)").splitlines()
        return dict(line.split() for line in lines)

    def live_site(self) -> dict[str, bytes]:
        checkout = self.root / "live"
        shutil.rmtree(checkout, ignore_errors=True)
        git(self.root, "clone", "-q", f"file://{self.pages}", checkout)
        return tree(checkout)

    def assert_stops(self, *named: str, built: bool = False, **env: object) -> str:
        """停得住：报错点名，没留下能推的那一份。给了站点目录的是真推，站点仓库也一个引用都没变。"""
        before = self.refs()
        result = self.publish(**{"WIKI_PAGES_DRY_RUN": "0" if "WIKI_PAGES_OUT_DIR" in env else "1"} | env)
        assert result.returncode != 0, result.stdout
        assert not [word for word in named if word not in result.stdout], result.stdout
        assert not self.rehearsed.exists()
        assert self.refs() == before
        assert ("pnpm" in self.tools_called()) == built
        return result.stdout


@pytest.fixture(scope="module")
def tools(tmp_path_factory: pytest.TempPathFactory) -> Path:
    bin_dir = tmp_path_factory.mktemp("bin")
    (bin_dir / "fake_tools.py").write_text(FAKE_TOOLS, encoding="utf-8")
    for tool in ("uv", "pnpm", "gh"):
        (bin_dir / tool).write_text(f'#!/bin/sh\nexec "{sys.executable}" -B "{bin_dir}/fake_tools.py" {tool} "$@"\n')
        (bin_dir / tool).chmod(0o755)
    return bin_dir


@pytest.fixture(scope="module")
def template(tmp_path_factory: pytest.TempPathFactory, tools: Path) -> Path:
    w = World(tmp_path_factory.mktemp("wiki-publish"), tools)
    for rel in COPIED:
        (w.repo / rel).parent.mkdir(parents=True, exist_ok=True)
        if (REPO / rel).is_dir():
            shutil.copytree(REPO / rel, w.repo / rel, ignore=shutil.ignore_patterns("__pycache__"))
        else:
            shutil.copy(REPO / rel, w.repo / rel)
    w.write(
        "repo/.gitignore", ".temp/\n__pycache__/\noutput/\napps/negentropy-wiki/content/\napps/negentropy-wiki/out/\n"
    )
    w.write("repo/docs/README.md", "# 手册\n\n![架构](<./assets/架构 图.svg>)\n")
    w.write("repo/docs/assets/架构 图.svg", "<svg/>")
    w.write("repo/docs/research/010-a.md", "# 研究\n")

    w.write("library/_publication_.json", json.dumps({"id": "p-1", "name": "Wiki", "slug": "wiki", "version": 1}))
    w.write("library/graph.json", "{}")
    w.write("library/paper/_category_.json", json.dumps({"label": "论文"}))
    w.write("library/paper/loop.md", "---\ntitle: Loop\n---\n![封面](/assets/封面%201.png)\n")
    w.write("library/paper/harness.md", "---\ntitle: Harness\n---\n正文\n")
    w.write("library/assets/封面 1.png", b"cover")

    git(w.root, "init", "-q", "--bare", "-b", "master", "origin.git")
    git(w.root, "init", "-q", "-b", "master", "repo")
    w.commit("初始")
    git(w.repo, "remote", "add", "origin", w.root / "origin.git")
    git(w.repo, "push", "-q", "origin", "master")

    # 线上现状：比这次要发的多一页 negentropy/old，清单里确认过它可以消失。
    for page in ("", "negentropy/readme/", "negentropy/old/", "wiki/paper/loop/", "wiki/paper/harness/"):
        w.write(f"site/{page}index.html", "旧")
    w.write("site/CNAME", "wiki.example.com\n")
    git(w.root, "init", "-q", "-b", "master", "site")
    git(w.root / "site", "add", "-A")
    git(w.root / "site", "commit", "-q", "-m", "旧站")
    git(w.root, "clone", "-q", "--bare", "site", w.pages)
    w.write("removed-ok.txt", "negentropy/old\n")

    # 本机的全局 gitignore 挡着 .svg：站点里的图不能因此漏推。
    w.write("ignored-everywhere", "*.svg\n")
    w.home.mkdir()
    return w.root


@pytest.fixture
def world(template: Path, tools: Path, tmp_path: Path) -> World:
    w = World(tmp_path / "w", tools)
    shutil.copytree(template, w.root)
    git(w.repo, "remote", "set-url", "origin", w.root / "origin.git")
    w.write("gitconfig", f"[core]\n\texcludesFile = {w.root / 'ignored-everywhere'}\n")
    return w


# ---------------------------------------------------------------------------
# 六种该停的情况
# ---------------------------------------------------------------------------


def test_stops_on_uncommitted_draft(world: World) -> None:
    """新目录里的草稿要报到文件，不能只报到目录；中文名要读得懂。"""
    world.write("repo/docs/research/新目录/草稿.md", "# 草稿\n")
    world.assert_stops("docs/research/新目录/草稿.md")


def test_stops_on_gitignored_draft(world: World) -> None:
    """被 .gitignore 挡住的草稿不在 git status 里，但导出是扫磁盘的，照样会收。"""
    world.write("repo/docs/research/output/记录.md", "# 记录\n")
    world.assert_stops("docs/research/output/记录.md")


def test_stops_on_unpushed_commit(world: World) -> None:
    world.write("repo/docs/research/020-新文章.md", "# 新文章\n")
    world.commit("写了一篇")
    world.assert_stops("写了一篇", "docs/research/020-新文章.md")


@pytest.mark.parametrize("library", [None, "/no/such/library"])
def test_stops_without_library(world: World, library: str | None) -> None:
    world.assert_stops("WIKI_LIBRARY_DIR", library or "没设", WIKI_LIBRARY_DIR=library)


def test_stops_on_missing_image(world: World) -> None:
    """日志级别调高也要看得到原因：导出脚本的 stderr 已被接管成 INFO 级。"""
    (world.library / "assets/封面 1.png").unlink()
    world.assert_stops("wiki/paper/loop", "/assets/封面%201.png", NE_LOG_LEVEL="WARNING")


def test_stops_on_missing_article(world: World) -> None:
    """只有构建完才知道哪个网址没了，所以这一种停在构建之后、推送之前。"""
    (world.library / "paper/loop.md").unlink()
    world.assert_stops("wiki/paper/loop", built=True)


def test_stops_when_removed_pages_differ_from_list(world: World) -> None:
    """数量对得上、网址对不上：两边各多一个，都要写出来。"""
    world.write("removed-ok.txt", "negentropy/xx\n")
    world.assert_stops("negentropy/old", "negentropy/xx", built=True)


# ---------------------------------------------------------------------------
# 另外几种该停的
# ---------------------------------------------------------------------------


def test_stops_on_image_git_does_not_have(world: World) -> None:
    """文章提交了，图没有：被忽略的、放在 docs/ 外面的，查 docs/ 的那两道都看不到。"""
    world.write("repo/docs/research/output/忽略.png", "x")
    world.write("repo/images/改过.png", "提交的")
    images = "".join(f"![]({url})" for url in ("./output/忽略.png", "../../images/改过.png", "../../images/新.png"))
    world.write("repo/docs/research/020-b.md", f"# B\n\n{images}\n")
    world.commit("新文章", push=True)
    world.write("repo/images/改过.png", "后来改的")
    world.write("repo/images/新.png", "x")

    message = world.assert_stops("docs/research/output/忽略.png", "images/改过.png", "images/新.png")

    assert "架构 图.svg" not in message  # 提交过的不报


def test_stops_on_draft_saved_while_generating(world: World) -> None:
    """查完 docs/ 到真去扫它，中间 uv 可能要下载一分钟依赖：这时候存下的草稿也会被收进去。"""
    world.meanwhile("uv", DRAFT)
    world.assert_stops("docs/research/draft.md")


@pytest.mark.parametrize(
    ("step", "command"), [("pnpm", PREVIEW), ("rsync", REBUILD)], ids=["构建前预览", "拷走时只重建"]
)
def test_stops_when_rebuilt_before_the_site_is_copied(world: World, step: str, command: str) -> None:
    """别的构建也写 out/：站点拷走之前跑一次，拷到的可能是带草稿的，也可能只有半份。"""
    world.meanwhile(step, command)
    world.assert_stops("有别的构建重写了 content/ 或 out/", built=True)


def test_stops_when_build_leaves_no_site(world: World) -> None:
    """构建成功返回，却没写 out/：里面还是上次预览的，可能带草稿，不能当成这次演练出来的。"""
    world.write("repo/apps/negentropy-wiki/out/index.html", "上次预览的")
    world.assert_stops("站点目录里没有 index.html", built=True, NO_EXPORT="1")


@pytest.mark.parametrize("dry_run", [None, "0"], ids=["没写", "写明不是演练"])
def test_unrehearsed_site_cannot_be_pushed(world: World, dry_run: str | None) -> None:
    """一上来就停，并说出两步怎么走；上一次演练过的还在，照着提示就能推。手动启动的后端点「发布」也走到这里。"""
    before, rehearsed = world.refs(), world.rehearse_by_hand()

    result = world.publish(WIKI_PAGES_DRY_RUN=dry_run)

    assert result.returncode != 0, result.stdout
    assert "WIKI_PAGES_DRY_RUN=1" in result.stdout
    assert f"WIKI_PAGES_OUT_DIR='{world.rehearsed}'" in result.stdout
    assert world.refs() == before
    assert world.tools_called() == set()
    assert tree(world.rehearsed) == rehearsed


def test_dry_run_other_than_0_or_1_is_rejected(world: World) -> None:
    """以前写 ``true`` 会当成不是演练，直接推上线。"""
    before = world.refs()
    world.rehearse_by_hand()

    result = world.push(WIKI_PAGES_DRY_RUN="true")

    assert result.returncode != 0, result.stdout
    assert "只能是 0 或 1，现在是：true" in result.stdout
    assert world.refs() == before


def test_backend_started_by_cli_cannot_push(world: World) -> None:
    """``cli.sh`` 启动的后端拿不到手动发布用的两个变量：线上推不动，本地站点也不重建。"""
    before = world.refs()

    result = world.run(
        "-c",
        """
        source scripts/cli.sh
        port_in_use() { return 1; }
        wait_for_health() { wait "$(cat "$(pid_file "$1")")"; }
        run_dir_init
        start_service backend || true
        wait
        """,
        WIKI_PAGES_OUT_DIR=world.root / "site",
        WIKI_PAGES_DRY_RUN=None,
    )

    log = (world.repo / ".temp/run/backend.log").read_text(encoding="utf-8")
    assert "没给 WIKI_PAGES_OUT_DIR，不能推" in log, result.stdout + log
    assert "WIKI_LIBRARY_DIR 要指向文章目录" in log, log
    assert world.refs() == before


# ---------------------------------------------------------------------------
# 放行
# ---------------------------------------------------------------------------


def test_publishes_exactly_what_was_built(world: World) -> None:
    """推上去的就是 out/ 的全部，自定义域名留着，旧站先备份；不是 GitHub 的仓库拿不到 token。"""
    old = world.refs()["master"]

    rehearsal, result = world.publish(), world.push()

    assert rehearsal.returncode == result.returncode == 0, rehearsal.stdout + result.stdout
    assert "assets/repo/docs/assets/架构 图.svg" in tree(world.out)
    assert world.live_site() == tree(world.out) | {".nojekyll": b"", "CNAME": b"wiki.example.com\n"}
    assert [sha for name, sha in world.refs().items() if name.startswith("master-archive-")] == [old]


def test_source_links_are_pinned_to_last_docs_commit(world: World) -> None:
    """不等合并就能发，所以不能指向分支；没碰 docs/ 的提交不改链接，没推送也不拦。"""
    world.write("repo/docs/research/020-b.md", "# B\n\n[源码](../../scripts/sync-wiki-content.sh)\n")
    world.commit("改 docs", push=True)
    pinned = git(world.repo, "rev-parse", "HEAD").strip()
    world.write("repo/notes.txt", "跟 docs 无关\n")
    world.commit("改别的")

    result = world.publish()

    assert result.returncode == 0, result.stdout
    page = (world.out / "negentropy/research/020-b/index.html").read_text(encoding="utf-8")
    assert f"/blob/{pinned}/scripts/sync-wiki-content.sh" in page


@pytest.mark.parametrize(
    ("origin", "warned"),
    [
        ("{root}/origin.git", True),
        ("file://{root}/origin.git", True),
        ("https://github.com/owner/repo.git", False),
        ("git@github.com:owner/repo.git", False),
    ],
)
def test_local_origin_is_warned_about_but_not_blocked(world: World, origin: str, warned: bool) -> None:
    """克隆自本机目录时，「推送过」只说明在那个目录里有，不说明 GitHub 上有。"""
    git(world.repo, "remote", "set-url", "origin", origin.format(root=world.root))

    output = world.publish(WIKI_LIBRARY_DIR=None).stdout  # 停在下一道检查，省得真的构建

    assert "WIKI_LIBRARY_DIR 要指向文章目录" in output
    assert ("没法确认 docs/ 的提交是不是已经在 GitHub 上" in output) == warned


@pytest.mark.parametrize(
    ("suffixes", "expected"),
    [(None, {"230-agent-skills"}), ('["-skills.md"]', {"230-agent-skills.zh", PLAN.removesuffix(".md")})],
    ids=["默认", "外面设过"],
)
def test_plan_is_left_out_unless_overridden(world: World, suffixes: str | None, expected: set[str]) -> None:
    """没定稿的规划草案默认不发，同编号的另一篇照发；外面设过的，整个以外面为准。"""
    for name in (PLAN, "230-agent-skills.md", "230-agent-skills.zh.md"):
        world.write(f"repo/docs/research/{name}", f"# {name}\n")
    world.commit("三篇", push=True)

    result = world.publish(NE_KNOWLEDGE_WIKI_DOCS_SYNC__EXCLUDE_SUFFIXES=suffixes)

    assert result.returncode == 0, result.stdout
    assert {page.name for page in (world.out / "negentropy/research").glob("230-*")} == expected


def test_default_exclusions_still_match_something() -> None:
    """默认排除哪些写死在脚本里：配置里的默认加了新的，或者那篇规划改了名，不回来改就会悄悄上线。"""
    script = (REPO / "scripts/sync-wiki-content.sh").read_text(encoding="utf-8")
    default = re.search(r"EXCLUDE_SUFFIXES='(.+)'", script)
    assert default

    assert json.loads(default[1]) == [*WikiDocsSyncSettings().exclude_suffixes, PLAN]
    assert len([*(REPO / "docs").rglob(PLAN)]) == 1


# ---------------------------------------------------------------------------
# 演练，再推演练过的那一份
# ---------------------------------------------------------------------------


def test_dry_run_sets_the_site_aside_and_pushes_nothing(world: World) -> None:
    before = world.refs()
    world.write("repo/.temp/wiki-pages-rehearsed/old/index.html", "上一次演练的")

    result = world.publish()

    assert result.returncode == 0, result.stdout
    assert world.refs() == before
    assert tree(world.rehearsed) == tree(world.out)
    assert not (world.rehearsed / ".git").exists()
    assert f"WIKI_PAGES_OUT_DIR='{world.rehearsed}'" in result.stdout


def test_half_copied_site_is_not_left_to_push(world: World) -> None:
    """拷到一半断了（比如磁盘满）：网址可能都在、图却不全，推送前的比对看不出来。"""
    world.write("bin/rsync", f'#!/bin/sh\n{shutil.which("rsync", path=world.path)} "$@"\nexit 1\n').chmod(0o755)

    assert world.publish().returncode != 0
    assert not world.rehearsed.exists()


def test_failed_rehearsal_leaves_nothing_to_push(world: World) -> None:
    """上一次演练的那份要是还在，照着文档接着推，上线的就是它。"""
    world.write("repo/.temp/wiki-pages-rehearsed/index.html", "上一次演练的")
    (world.library / "assets/封面 1.png").unlink()

    assert world.publish().returncode != 0
    assert not world.rehearsed.exists()


@pytest.mark.parametrize(
    ("doc", "rehearse", "push"),
    [
        ("deployment.md", "#### 第一步：演练", "#### 第二步：推演练过的那一份"),
        ("user-guide/publishing.md", "2. **演练**", "4. **推上线**"),
    ],
)
def test_documented_steps_push_the_rehearsed_site_not_the_preview(
    world: World, doc: str, rehearse: str, push: str
) -> None:
    """照文档演练，中间在本地预览一次带草稿的，再照文档推送：上线的是演练过的那一份。"""

    def follow(heading: str) -> None:
        command = documented(doc, heading).replace("<文章目录>", str(world.library))
        command = command.replace("<清单文件>", str(world.root / "removed-ok.txt"))
        result = world.run("-ec", command, WIKI_LIBRARY_DIR=None, WIKI_PAGES_DRY_RUN=None)
        assert result.returncode == 0, result.stdout
        assert "没查过它是不是演练出来的" not in result.stdout

    follow(rehearse)
    rehearsed = tree(world.out)
    world.write("repo/docs/research/draft.md", "# 演练之后写的\n")
    assert world.run("scripts/build-wiki-local.sh").returncode == 0
    assert "negentropy/research/draft/index.html" in tree(world.out)
    follow(push)

    assert world.live_site() == rehearsed | {".nojekyll": b"", "CNAME": b"wiki.example.com\n"}


def test_out_dir_is_pushed_without_regenerating(world: World) -> None:
    """同一份可以再演练一遍；不重新生成、不重新构建，也用不着文章目录。"""
    rehearsed = world.rehearse_by_hand()

    again = world.push(WIKI_LIBRARY_DIR=None, WIKI_PAGES_DRY_RUN="1")
    result = world.push(WIKI_LIBRARY_DIR=None)

    assert again.returncode == result.returncode == 0, again.stdout + result.stdout
    assert f"WIKI_PAGES_OUT_DIR='{world.rehearsed}'" in again.stdout
    assert world.tools_called() == set()
    assert world.live_site() == rehearsed | {".nojekyll": b"", "CNAME": b"wiki.example.com\n"}


def test_documented_rollback_restores_the_old_site(world: World) -> None:
    """照文档把备份分支推回去：不是演练出来的也放行，但要说一声。这里没设 TMPDIR，Linux 上通常也没有。"""
    old = world.live_site()
    world.rehearse_by_hand()
    assert world.push().returncode == 0
    backup = next(name for name in world.refs() if name.startswith("master-archive-"))
    world.write("removed-ok.txt", "wiki/paper/new\n")
    pages = "github.com/ThreeFish-AI/threefish-ai.github.io.git"
    redirects = "".join(f"    insteadOf = https://{user}{pages}\n" for user in ("", "x-access-token@"))
    world.write("gitconfig", f'[url "file://{world.pages}"]\n{redirects}')

    command = documented("deployment.md", "**回滚 Pages**").replace("master-archive-<时间戳>", backup)
    command = command.replace("<清单文件>", str(world.root / "removed-ok.txt"))
    result = world.run(
        "-ec", command + 'rm -rf "$T"', WIKI_PAGES_REPO=None, WIKI_LIBRARY_DIR=None, WIKI_PAGES_DRY_RUN=None
    )

    assert result.returncode == 0, result.stdout
    assert "没查过它是不是演练出来的" in result.stdout
    assert world.live_site() == old | {".nojekyll": b""}


def test_out_dir_still_checks_removed_pages(world: World) -> None:
    world.write("elsewhere/index.html", "只剩首页")
    world.assert_stops("wiki/paper/loop", WIKI_PAGES_OUT_DIR=world.root / "elsewhere")


def test_out_dir_rejects_own_build_output(world: World) -> None:
    """本地预览也写 out/，里面可能有草稿。要说出该用哪个目录；绕道符号链接也不行。"""
    world.write("repo/apps/negentropy-wiki/out/index.html", "预览的")
    (world.root / "link").symlink_to(world.out)
    world.assert_stops("WIKI_PAGES_OUT_DIR 不能是", str(world.rehearsed), WIKI_PAGES_OUT_DIR=world.root / "link")


def test_out_dir_rejects_the_working_copy(world: World) -> None:
    """演练日志里也打印了工作副本的路径；它每次都先被删掉，拿它当站点会什么都没推还报成功。"""
    world.write("repo/.temp/wiki-pages-repo/index.html", "上一次的工作副本")
    world.assert_stops("WIKI_PAGES_OUT_DIR 不能是", WIKI_PAGES_OUT_DIR=world.repo / ".temp/wiki-pages-repo")


@pytest.fixture
def github(world: World) -> Iterator[None]:
    """在 127.0.0.1 上顶替 github.com：凭 token 才能读写。只有真走一遍 HTTP 认证，git 才会去叫凭证助手。

    本机还配了「https://github.com/ 一律改走别处」：有人这样让 git 总是用 SSH。
    """

    class Handler(BaseHTTPRequestHandler):
        def do_GET(self) -> None:
            self.reply(b"")

        def do_POST(self) -> None:
            self.reply(self.rfile.read(int(self.headers["Content-Length"])))

        def reply(self, body: bytes) -> None:
            if self.headers["Authorization"] != f"Basic {BASIC_AUTH}":
                self.send_response(401)
                self.send_header("WWW-Authenticate", "Basic")
                self.end_headers()
                return
            path, _, query = self.path.partition("?")
            env = {
                "PATH": os.environ["PATH"],
                "GIT_PROJECT_ROOT": str(world.root),
                "GIT_HTTP_EXPORT_ALL": "1",
                "REMOTE_USER": "bot",
                "REQUEST_METHOD": self.command,
                "PATH_INFO": path,
                "QUERY_STRING": query,
                "CONTENT_TYPE": self.headers.get("Content-Type", ""),
            }
            answer = subprocess.run(["git", "http-backend"], env=env, input=body, capture_output=True, check=True)
            headers, _, content = answer.stdout.partition(b"\r\n\r\n")
            self.send_response(200)
            for line in headers.decode().splitlines():
                self.send_header(*line.split(": ", 1))
            self.end_headers()
            self.wfile.write(content)

        def log_message(self, *args: object) -> None:
            pass

    server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    world.write(
        "gitconfig",
        f"""
[url "http://x-access-token@127.0.0.1:{server.server_port}/"]
    insteadOf = https://x-access-token@github.com/owner/
[url "{world.root}/ssh/"]
    insteadOf = https://github.com/
[credential]
    helper = "!f() {{ echo $1 >> {world.root}/keychain; }}; f"
""",
    )
    yield
    server.shutdown()
    server.server_close()


@pytest.mark.usefixtures("github")
@pytest.mark.parametrize("url", ["git@github.com:owner/pages.git", "https://github.com/owner/pages.git"])
def test_token_pushes_and_leaves_no_trace(world: World, url: str) -> None:
    """两种写法都凭 token 走 HTTPS；用完后日志、磁盘、git 子进程的参数、钥匙串里都没有它。"""
    trace = world.root / "trace.txt"
    world.rehearse_by_hand()

    result = world.push(WIKI_PAGES_REPO=url, GIT_TRACE=trace)

    assert result.returncode == 0, result.stdout
    assert "wiki/paper/new/index.html" in world.live_site()
    assert len(world.refs()) == 2
    assert "remote-http" in trace.read_text(encoding="utf-8")
    world.write("repo/.temp/output.txt", result.stdout)
    written = [trace, *(path for path in (world.repo / ".temp").rglob("*") if path.is_file())]
    leaked = re.compile(f"{TOKEN}|{BASIC_AUTH}".encode())
    assert [path for path in written if leaked.search(path.read_bytes())] == []
    assert not (world.root / "keychain").exists()
    assert list(world.home.rglob("*")) == []


# ---------------------------------------------------------------------------
# 不挑机器
# ---------------------------------------------------------------------------


@pytest.mark.parametrize("no_python", [None, "1"], ids=["有 Python 3.13", "没有，要 uv 下载"])
def test_writes_nothing_into_home(world: World, no_python: str | None) -> None:
    """uv 的缓存、它下载的 Python、Next.js 的遥测配置默认都写 HOME。"""
    result = world.publish(NO_PYTHON=no_python)

    assert result.returncode == 0, result.stdout
    assert list(world.home.rglob("*")) == []


def test_user_config_written_for_the_backend_does_not_interfere(world: World) -> None:
    """本机的 ~/.negentropy/config.yaml 是给后端用的：退役的取值不能挡住发布，日志也不能写到它指的地方。"""
    log = world.root / "elsewhere.log"
    world.write(
        "home/.negentropy/config.yaml",
        f"services:\n  artifact_backend: gcs\nlogging:\n  sinks: file\n  file_path: {log}\n",
    )

    result = world.publish()

    assert result.returncode == 0, result.stdout
    assert not log.exists()


def test_docs_always_come_from_this_checkout(world: World) -> None:
    """配置文件和环境变量里指过别的 docs/，发出去的仍然是这份仓库里的。"""
    elsewhere = world.write("elsewhere/README.md", "# 别处的手册\n").parent
    world.write("home/.negentropy/config.yaml", f"knowledge:\n  wiki_docs_sync:\n    docs_root: {elsewhere}\n")

    result = world.publish(NE_KNOWLEDGE_WIKI_DOCS_SYNC__DOCS_ROOT=elsewhere)

    assert result.returncode == 0, result.stdout
    assert "negentropy/research/010-a/index.html" in tree(world.out)


def test_site_is_built_from_the_content_that_was_checked(world: World) -> None:
    """终端里设过 ``WIKI_CONTENT_DIR``、``NODE_ENV`` 也不管用：前者会构建另一份内容，后者会让构建不写 out/。"""
    pages = {"wiki": ["paper/loop", "paper/harness", "paper/draft"], "negentropy": ["readme"]}
    index = {"pubs": {pub: {"entry_slug_to_id": dict.fromkeys(slugs, "x")} for pub, slugs in pages.items()}}
    world.write("elsewhere/index.json", json.dumps(index))
    world.write("elsewhere/assets/a.png", "x")

    result = world.publish(WIKI_CONTENT_DIR=world.root / "elsewhere", NODE_ENV="test")

    assert result.returncode == 0, result.stdout
    assert "wiki/paper/draft/index.html" not in tree(world.rehearsed)


def test_second_publish_steps_aside(world: World) -> None:
    """已经有一次发布在跑：说明是哪个进程，正常退出，什么都不动。"""
    world.write("repo/.temp/wiki-pages-publish.lock/pid", str(os.getpid()))

    result = world.publish(LANG="en_US.UTF-8")

    assert result.returncode == 0, result.stdout
    assert f"pid {os.getpid()}" in result.stdout
    assert world.tools_called() == set()


@pytest.mark.parametrize("script", sorted((REPO / "scripts").glob("*.sh")), ids=lambda path: path.name)
def test_variables_are_braced_before_fullwidth_punctuation(script: Path) -> None:
    """macOS 自带的 bash 3.2 会把 ``$DIR：`` 里全角冒号的首字节算进变量名，``set -u`` 下直接退出。

    CI 的 bash 5 没有这个毛病，跑起来看不出，只能查写法。
    """
    assert re.findall(r"\$\w+[^\x00-\x7f]", script.read_text(encoding="utf-8"), re.ASCII) == []

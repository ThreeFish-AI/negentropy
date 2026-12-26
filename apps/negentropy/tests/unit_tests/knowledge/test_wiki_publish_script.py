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
import threading
from base64 import b64encode
from collections.abc import Iterator
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parents[5]
SRC = "apps/negentropy/src/negentropy"
COPIED = [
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

FAKE_TOOLS = '''
import json, os, pathlib, runpy, shutil, sys, tomllib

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
    content, out = (pathlib.Path("apps/negentropy-wiki") / name for name in ("content", "out"))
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
    identity = ["-c", "user.name=t", "-c", "user.email=t@example.com", "-c", "core.quotePath=false"]
    return subprocess.run(
        ["git", *identity, *map(str, args)], cwd=cwd, env=env, capture_output=True, encoding="utf-8", check=True
    ).stdout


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
        self.out, self.content = self.repo / "apps/negentropy-wiki/out", self.repo / "apps/negentropy-wiki/content"

    def write(self, rel: str, content: str | bytes) -> Path:
        path = self.root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(content.encode() if isinstance(content, str) else content)
        return path

    def commit(self, message: str) -> None:
        git(self.repo, "add", "-A")
        git(self.repo, "commit", "-q", "-m", message)

    def publish(self, **env: object) -> subprocess.CompletedProcess[str]:
        """默认演练；传 ``None`` 表示不设这个变量。"""
        merged = {
            "HOME": self.home,
            "PATH": f"{self.tools}:{Path(shutil.which('git') or '').parent}:/usr/bin:/bin",
            "LANG": "C.UTF-8",
            "CALLS": self.calls,
            "GIT_CONFIG_GLOBAL": self.root / "gitconfig",
            "GIT_CONFIG_NOSYSTEM": "1",
            "GIT_TERMINAL_PROMPT": "0",
            "WIKI_LIBRARY_DIR": self.library,
            "WIKI_PAGES_REPO": f"file://{self.pages}",
            "WIKI_PAGES_REMOVED_OK": self.root / "removed-ok.txt",
            "WIKI_PAGES_DRY_RUN": "1",
        } | env
        return subprocess.run(
            ["bash", str(self.repo / "scripts/publish-wiki-pages.sh")],
            cwd=self.root,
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
        """真发布（不是演练）也停得住：报错点名，站点仓库一个引用都没变。"""
        before = self.refs()
        result = self.publish(**{"WIKI_PAGES_DRY_RUN": "0"} | env)
        assert result.returncode != 0, result.stdout
        assert not [word for word in named if word not in result.stdout], result.stdout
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
# 放行
# ---------------------------------------------------------------------------


def test_publishes_exactly_what_was_built(world: World) -> None:
    """推上去的就是 out/ 的全部，自定义域名留着，旧站先备份；不是 GitHub 的仓库拿不到 token。"""
    old = world.refs()["master"]

    result = world.publish(WIKI_PAGES_DRY_RUN="0")

    assert result.returncode == 0, result.stdout
    assert "assets/repo/docs/assets/架构 图.svg" in tree(world.out)
    assert world.live_site() == tree(world.out) | {".nojekyll": b"", "CNAME": b"wiki.example.com\n"}
    assert [sha for name, sha in world.refs().items() if name.startswith("master-archive-")] == [old]


def test_source_links_are_pinned_to_last_docs_commit(world: World) -> None:
    """不等合并就能发，所以不能指向分支；没碰 docs/ 的提交不改链接，没推送也不拦。"""
    world.write("repo/docs/research/020-b.md", "# B\n\n[源码](../../scripts/sync-wiki-content.sh)\n")
    world.commit("改 docs")
    git(world.repo, "push", "-q", "origin", "master")
    pinned = git(world.repo, "rev-parse", "HEAD").strip()
    world.write("repo/notes.txt", "跟 docs 无关\n")
    world.commit("改别的")

    result = world.publish()

    assert result.returncode == 0, result.stdout
    page = (world.out / "negentropy/research/020-b/index.html").read_text(encoding="utf-8")
    assert f"/blob/{pinned}/scripts/sync-wiki-content.sh" in page


def test_dry_run_pushes_nothing(world: World) -> None:
    before = world.refs()

    result = world.publish()

    assert result.returncode == 0, result.stdout
    assert world.refs() == before
    assert f"WIKI_PAGES_OUT_DIR='{world.out}'" in result.stdout


def test_out_dir_pushes_rehearsed_site_as_is(world: World) -> None:
    """推演练过的那一份：不重新生成、不重新构建，docs/ 后来的改动和文章目录都不影响它。"""
    assert world.publish().returncode == 0
    rehearsed = world.root / "rehearsed"
    world.out.rename(rehearsed)
    world.calls.unlink()
    world.write("repo/docs/research/draft.md", "# 演练之后写的\n")
    world.write("repo/docs/README.md", "# 演练之后改的\n")

    result = world.publish(WIKI_PAGES_OUT_DIR=rehearsed, WIKI_LIBRARY_DIR=None, WIKI_PAGES_DRY_RUN="0")

    assert result.returncode == 0, result.stdout
    assert world.tools_called() == set()
    assert world.live_site() == tree(rehearsed) | {".nojekyll": b"", "CNAME": b"wiki.example.com\n"}


def test_out_dir_still_checks_removed_pages(world: World) -> None:
    world.write("rehearsed/index.html", "只剩首页")
    world.assert_stops("wiki/paper/loop", WIKI_PAGES_OUT_DIR=world.root / "rehearsed")


def test_out_dir_rejects_the_working_copy(world: World) -> None:
    """演练日志里也打印了工作副本的路径；它每次都先被删掉，拿它当站点会什么都没推还报成功。"""
    assert world.publish().returncode == 0
    world.calls.unlink()
    world.assert_stops("WIKI_PAGES_OUT_DIR", WIKI_PAGES_OUT_DIR=world.repo / ".temp/wiki-pages-repo")


@pytest.fixture
def github(world: World) -> Iterator[None]:
    """在 127.0.0.1 上顶替 github.com：凭 token 才能读写。只有真走一遍 HTTP 认证，git 才会去叫凭证助手。"""
    authorized = "Basic " + b64encode(f"x-access-token:{TOKEN}".encode()).decode()

    class Handler(BaseHTTPRequestHandler):
        def do_GET(self) -> None:
            self.reply(b"")

        def do_POST(self) -> None:
            self.reply(self.rfile.read(int(self.headers["Content-Length"])))

        def reply(self, body: bytes) -> None:
            if self.headers["Authorization"] != authorized:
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
[url "http://x-access-token:{TOKEN}@127.0.0.1:{server.server_port}/"]
    insteadOf = https://x-access-token:{TOKEN}@github.com/owner/
[credential]
    helper = "!f() {{ echo $1 >> {world.root}/keychain; }}; f"
""",
    )
    yield
    server.shutdown()
    server.server_close()


@pytest.mark.usefixtures("github")
@pytest.mark.parametrize("url", ["git@github.com:owner/pages.git", "https://github.com/owner/pages.git"])
def test_github_repo_is_pushed_with_token(world: World, url: str) -> None:
    """两种写法都换成带 token 的 HTTPS 地址；token 不进日志，也不被凭证助手存进钥匙串。"""
    result = world.publish(WIKI_PAGES_REPO=url, WIKI_PAGES_DRY_RUN="0")

    assert result.returncode == 0, result.stdout
    assert "wiki/paper/harness/index.html" in world.live_site()
    assert len(world.refs()) == 2
    assert TOKEN not in result.stdout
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

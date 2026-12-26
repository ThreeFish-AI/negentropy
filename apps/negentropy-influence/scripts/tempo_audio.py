#!/usr/bin/env python3
# /// script
# requires-python = ">=3.11"
# dependencies = ["mutagen"]
# ///
"""工作区级薄包装：转发到 vibe-video skill 的配音整体提速 tempo_audio.py。

argv 原样转发（--project / --check / --ffmpeg 均由 skill 侧解析）。
工作区锚由本文件位置自证（parent.parent = 工作区根），硬性覆写 VIBE_VIDEO_WORKSPACE
env，从任意 CWD 调用都锚定本工作区，不依赖调用现场。

上面的 mutagen 是替 skill 那份声明的，本文件不 import 也不能删：各集 README 的命令
不带 --with，依赖靠这个头装好，再由 sys.executable 带进子进程。
"""

from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path


def _skill_scripts() -> Path:
    """定位 skill 的 scripts 目录；找不到即大声退出。"""
    candidates = []
    if env := os.environ.get("VIBE_VIDEO_HOME"):
        candidates.append(Path(env).expanduser())
    candidates += [
        Path.home() / ".claude" / "skills" / "vibe-video",
        Path.home() / ".agents" / "skills" / "vibe-video",
    ]
    for c in candidates:
        p = c / "scripts"
        # 须见 SKILL.md 哨兵：工作区根也有 scripts/pipeline.py（误中即自递归）
        if (c / "SKILL.md").is_file() and (p / "pipeline.py").is_file():
            return p
    listed = "\n  ".join(str(c) for c in candidates)
    sys.exit(
        "找不到 vibe-video skill（按序尝试：\n  " + listed + "\n）。\n"
        "  安装：git clone https://github.com/ThreeFish-AI/vibe-video <目录>\n"
        "        ln -s <目录> ~/.claude/skills/vibe-video"
        "   # 或设 VIBE_VIDEO_HOME=<目录>"
    )


if __name__ == "__main__":
    os.environ["VIBE_VIDEO_WORKSPACE"] = str(Path(__file__).resolve().parent.parent)
    sys.exit(
        subprocess.run(
            [sys.executable, str(_skill_scripts() / "tempo_audio.py"), *sys.argv[1:]],
            check=False,
        ).returncode
    )

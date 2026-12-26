"""tempo_audio.py 的转发契约。提速本身由 vibe-video 的 tests/test_tempo_audio.py 测，这里不重测。

uv run --no-project --with pytest pytest apps/negentropy-influence/scripts/tests -q
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

WRAPPER = Path(__file__).resolve().parents[1] / "tempo_audio.py"


def run(*args: str, skill: Path, cwd: Path) -> subprocess.CompletedProcess[str]:
    """HOME 一并换掉：本机装好的 vibe-video 不许顶上来。"""
    return subprocess.run(
        [sys.executable, str(WRAPPER), *args],
        cwd=cwd,
        env=os.environ | {"VIBE_VIDEO_HOME": str(skill), "HOME": str(cwd)},
        capture_output=True,
        encoding="utf-8",
        check=False,
    )


def test_forwards_args_exit_code_and_dependencies(tmp_path):
    skill = tmp_path / "skill"
    (skill / "scripts").mkdir(parents=True)
    (skill / "SKILL.md").touch()
    (skill / "scripts" / "pipeline.py").touch()
    (skill / "scripts" / "tempo_audio.py").write_text(
        "import json, sys\n"
        "print(json.dumps([sys.executable, *sys.argv[1:]]))\n"
        "sys.exit(7)\n"
    )
    args = ["--project", "某 集", "--check"]
    r = run(*args, skill=skill, cwd=tmp_path)
    # 同一个解释器，PEP 723 头里替 skill 装的 mutagen 才带得过去
    assert (json.loads(r.stdout), r.returncode) == ([sys.executable, *args], 7)
    assert '\n# dependencies = ["mutagen"]\n' in WRAPPER.read_text(encoding="utf-8")


def test_missing_skill_exits_loudly(tmp_path):
    r = run("--help", skill=tmp_path / "none", cwd=tmp_path)
    assert r.returncode != 0
    assert "找不到 vibe-video skill" in r.stderr and "git clone" in r.stderr

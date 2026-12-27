"""``test_github_workflows.py`` 的跳过条件：搬到有自己 workflow 的仓库里也不该红。"""

from __future__ import annotations

import shutil
import subprocess
import sys
from pathlib import Path


def test_skips_in_a_repo_that_has_only_other_workflows(tmp_path: Path) -> None:
    workflows = tmp_path / ".github" / "workflows"
    workflows.mkdir(parents=True)
    (workflows / "other.yml").write_text("on: push\n", encoding="utf-8")
    tests = tmp_path / "apps" / "negentropy-perceives" / "tests" / "unit"
    tests.mkdir(parents=True)
    copied = shutil.copy(Path(__file__).with_name("test_github_workflows.py"), tests)

    done = subprocess.run(
        [sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", str(copied)],
        cwd=tmp_path,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=120,
    )

    assert done.returncode == 0, done.stdout[-2000:]
    assert "skipped" in done.stdout

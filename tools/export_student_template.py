#!/usr/bin/env python
"""강사용 소스 저장소 -> 학습자용 템플릿 저장소 폴더(dist/student-template) 생성.

정답(solutions/, lab_src/), 강사용 스펙(lab_specs/), 빌드 도구는 제외하고
학습자용 노트북(labs/), 실습 가이드(guides/), datasets/, labenv/, devcontainer 만 포함한다.
생성된 폴더를 새 GitHub 저장소로 push 한 뒤 Settings > Template repository 를 켜면 된다.
"""
import json
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "dist" / "student-template"


def main():
    subprocess.check_call([sys.executable, str(ROOT / "tools" / "build_notebooks.py")])
    subprocess.check_call([sys.executable, str(ROOT / "tools" / "build_guides.py")])
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir(parents=True)
    for name in ["labs", "guides", "datasets", "labenv", ".devcontainer"]:
        if (ROOT / name).exists():
            shutil.copytree(ROOT / name, OUT / name, ignore=shutil.ignore_patterns("__pycache__", ".ipynb_checkpoints"))
    for name in ["requirements.txt", "pyproject.toml", "STUDENT_README.md", ".gitignore"]:
        if (ROOT / name).exists():
            shutil.copy(ROOT / name, OUT / ("README.md" if name == "STUDENT_README.md" else name))
    dc = OUT / ".devcontainer" / "devcontainer.json"
    cfg = json.loads(dc.read_text(encoding="utf-8"))
    cfg["postCreateCommand"] = "pip install --upgrade pip && pip install -r requirements.txt && pip install -e ."
    dc.write_text(json.dumps(cfg, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"student template -> {OUT}")


if __name__ == "__main__":
    main()

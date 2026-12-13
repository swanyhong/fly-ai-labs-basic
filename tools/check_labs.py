#!/usr/bin/env python
"""실습 프로젝트 검증.

1) 스펙 필수 필드 검증
2) 학습자용 노트북의 `## Step N.` 제목이 스펙의 steps 와 일치하는지 검증
3) 정답 노트북을 LAB_SMOKE=1, MPLBACKEND=Agg 로 실행(오류 시 실패)
   사용법: python tools/check_labs.py [--run] [ID ...]
"""
import os
import re
import sys
from pathlib import Path

import nbformat as nbf
from nbclient import NotebookClient

sys.path.insert(0, str(Path(__file__).parent))
from labspec import load_specs, notebook_path, solution_path, validate  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent


def main(argv):
    run = "--run" in argv
    ids = [a for a in argv if not a.startswith("--")]
    specs = load_specs(ROOT)
    bad = 0
    for sid, s in specs.items():
        if ids and sid not in ids:
            continue
        errs = validate(s, ROOT)
        nbp = ROOT / notebook_path(s)
        if not errs:
            if not nbp.exists():
                errs.append(f"{sid}: 노트북 없음 (python tools/build_notebooks.py 실행) {nbp}")
            else:
                nb = nbf.read(nbp, as_version=4)
                heads = [re.match(r"#+\s*Step\s*(\d+)\.\s*(.*)", l.strip())
                         for c in nb.cells if c.cell_type == "markdown" for l in c.source.splitlines()]
                nums = [int(m.group(1)) for m in heads if m]
                if nums != list(range(1, len(s["steps"]) + 1)):
                    errs.append(f"{sid}: 노트북 Step 제목 {nums} != 스펙 steps 1..{len(s['steps'])}")
        if not errs and run:
            os.environ.update(LAB_SMOKE="1", MPLBACKEND="Agg", PYTHONPATH=str(ROOT), TF_CPP_MIN_LOG_LEVEL="2")
            sol = nbf.read(ROOT / solution_path(s), as_version=4)
            try:
                NotebookClient(sol, timeout=900, kernel_name="python3",
                               resources={"metadata": {"path": str(nbp.parent)}}).execute()
            except Exception as e:  # noqa: BLE001
                errs.append(f"{sid}: 정답 노트북 실행 실패: {str(e)[-600:]}")
        status = "OK " if not errs else "ERR"
        print(f"[{status}] {sid} {s.get('title', '')}")
        for e in errs:
            print("   -", e)
        bad += bool(errs)
    print("실패:", bad)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

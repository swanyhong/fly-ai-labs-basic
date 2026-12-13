#!/usr/bin/env python
"""lab_src/**/*.py (percent 형식) -> labs/**/*.ipynb (학습자용) + solutions/**/*.ipynb (정답).

규칙
- `# %% [markdown]` 셀: 각 줄의 선행 `# ` 를 제거해 마크다운으로 변환
- `# %%` 셀: 코드 셀
- `# TODO-START: 힌트` ~ `# TODO-END` 블록: 정답본에는 그대로, 학습자용에는 `# TODO: 힌트` + `...` 로 치환
"""
import re
import sys
from pathlib import Path

import nbformat as nbf

ROOT = Path(__file__).resolve().parent.parent
CELL_RE = re.compile(r"^# %%(?P<md> \[markdown\])?\s*$")


def parse(text):
    cells, cur, kind = [], [], None
    for line in text.splitlines():
        m = CELL_RE.match(line)
        if m:
            if kind is not None:
                cells.append((kind, cur))
            kind, cur = ("markdown" if m.group("md") else "code"), []
        else:
            cur.append(line)
    if kind is not None:
        cells.append((kind, cur))
    return cells


def strip_blank(lines):
    while lines and not lines[0].strip():
        lines = lines[1:]
    while lines and not lines[-1].strip():
        lines = lines[:-1]
    return lines


def to_student(lines):
    out, skipping = [], False
    for ln in lines:
        s = ln.strip()
        if s.startswith("# TODO-START"):
            hint = s.split(":", 1)[1].strip() if ":" in s else "코드를 작성하세요"
            indent = ln[: len(ln) - len(ln.lstrip())]
            out += [f"{indent}# TODO: {hint}", f"{indent}..."]
            skipping = True
        elif s.startswith("# TODO-END"):
            skipping = False
        elif not skipping:
            out.append(ln)
    return out


def to_solution(lines):
    return [l for l in lines if not l.strip().startswith(("# TODO-START", "# TODO-END"))]


def make_nb(cells, student):
    nb = nbf.v4.new_notebook()
    nb.metadata["kernelspec"] = {"display_name": "Python 3", "language": "python", "name": "python3"}
    for kind, lines in cells:
        if kind == "markdown":
            body = "\n".join(re.sub(r"^# ?", "", l) for l in strip_blank(lines))
            nb.cells.append(nbf.v4.new_markdown_cell(body))
        else:
            lines = strip_blank(to_student(lines) if student else to_solution(lines))
            nb.cells.append(nbf.v4.new_code_cell("\n".join(lines)))
    return nb


def main():
    n = 0
    for src in sorted((ROOT / "lab_src").rglob("*.py")):
        rel = src.relative_to(ROOT / "lab_src").with_suffix(".ipynb")
        cells = parse(src.read_text(encoding="utf-8"))
        for outdir, student in (("labs", True), ("solutions", False)):
            dst = ROOT / outdir / rel
            dst.parent.mkdir(parents=True, exist_ok=True)
            nbf.write(make_nb(cells, student), dst)
        n += 1
    print(f"{n} notebooks built (labs/ + solutions/)")


if __name__ == "__main__":
    sys.exit(main())

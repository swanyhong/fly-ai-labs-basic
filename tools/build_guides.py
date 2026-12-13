#!/usr/bin/env python
"""lab_specs/*.yaml -> guides/<ID>.md + guides/README.md(전체 실습 목차)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from labspec import load_specs, notebook_path, solution_path  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent


def guide(s):
    nb = notebook_path(s)
    L = [f"# {s['id']} · {s['title']}", ""]
    L += ["| 항목 | 내용 |", "|---|---|",
          f"| 예상 시간 | {s['time_min']}분 |",
          f"| 실습 노트북 | `{nb}` |",
          f"| 교재 출처 | {'; '.join(s['sources'])} |"]
    if s.get("prerequisites"):
        L.append(f"| 선수 지식 | {', '.join(s['prerequisites'])} |")
    L += ["", "## 학습 목표", "", s["objective"].strip(), ""]
    if s.get("changes"):
        L += ["> **교재 대비 변경 사항**: " + s["changes"].strip().replace("\n", " "), ""]
    L += ["## 실습 시작하기", "",
          f"1. Codespaces(또는 로컬 Jupyter)에서 `{nb}` 를 엽니다.",
          "2. 커널은 **Python 3 (프로젝트 가상환경/기본 환경)** 을 선택합니다.",
          "3. 위에서부터 셀을 순서대로 실행하고, `# TODO` 로 표시된 곳을 직접 작성합니다.",
          "4. 막히면 아래 *문제 해결*을 먼저 확인하고, 마지막에 `" + solution_path(s) + "`(강사 제공)와 비교합니다.", ""]
    L += ["## 실습 절차", ""]
    for i, st in enumerate(s["steps"], 1):
        L += [f"### Step {i}. {st['title']}", "", st["detail"].strip(), ""]
        if st.get("expected"):
            L += ["**예상 결과**", "", "```text", st["expected"].rstrip(), "```", ""]
    L += ["## 최종 예상 결과", "", s["expected_result"].strip(), "", "## 검증 체크리스트", ""]
    L += [f"- [ ] {v}" for v in s["verify"]]
    L += ["", "## 문제 해결", "", "| 증상 | 해결 방법 |", "|---|---|"]
    L += [f"| {t['problem']} | {t['solution']} |" for t in s["troubleshooting"]]
    if s.get("extension"):
        L += ["", "## 도전 과제 (선택)", ""] + [f"- {e}" for e in s["extension"]]
    L += [""]
    return "\n".join(L)


def main():
    specs = load_specs(ROOT)
    out = ROOT / "guides"
    out.mkdir(exist_ok=True)
    for s in specs.values():
        (out / f"{s['id']}.md").write_text(guide(s), encoding="utf-8")
    idx = ["# 실습 가이드 목차", "", "| ID | 실습 | 시간 | 노트북 | 교재 출처 |", "|---|---|---|---|---|"]
    tot = 0
    for s in specs.values():
        idx.append(f"| [{s['id']}]({s['id']}.md) | {s['title']} | {s['time_min']}분 | `{notebook_path(s)}` | {'; '.join(s['sources'])} |")
        tot += s["time_min"]
    idx += ["", f"총 {len(specs)}개 실습 / {tot}분"]
    (out / "README.md").write_text("\n".join(idx) + "\n", encoding="utf-8")
    print(f"{len(specs)} guides written, total {tot} min")


if __name__ == "__main__":
    main()

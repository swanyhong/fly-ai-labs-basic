"""실습 스펙(lab_specs/*.yaml) 로더/검증기.

실습 가이드(guides/*.md)와 강의 슬라이드의 실습 슬라이드는 모두 이 스펙에서 생성되므로 항상 일치한다.
"""
from pathlib import Path

import yaml

REQUIRED = ["id", "chapter", "title", "time_min", "objective", "sources", "src", "steps",
            "expected_result", "verify", "troubleshooting", "instructor_notes"]


def load_specs(root):
    root = Path(root)
    specs = {}
    for f in sorted((root / "lab_specs").glob("*.yaml")):
        s = yaml.safe_load(f.read_text(encoding="utf-8"))
        s["_file"] = f.name
        specs[s["id"]] = s
    return specs


def notebook_path(spec):
    return "labs/" + spec["src"].split("lab_src/", 1)[1].rsplit(".", 1)[0] + ".ipynb"


def solution_path(spec):
    return notebook_path(spec).replace("labs/", "solutions/", 1)


def validate(spec, root):
    errs = []
    root = Path(root)
    for k in REQUIRED:
        if spec.get(k) in (None, "", [], {}):
            errs.append(f"{spec.get('id')}: 필수 필드 누락 '{k}'")
    if errs:
        return errs
    if spec["_file"] != f"{spec['id']}.yaml":
        errs.append(f"{spec['id']}: 파일명은 <id>.yaml 이어야 함 ({spec['_file']})")
    if not (root / spec["src"]).exists():
        errs.append(f"{spec['id']}: src 없음 {spec['src']}")
    for i, st in enumerate(spec["steps"], 1):
        if not st.get("title") or not st.get("detail"):
            errs.append(f"{spec['id']}: step {i} 에 title/detail 필요")
    if not 3 <= len(spec["steps"]) <= 8:
        errs.append(f"{spec['id']}: steps 는 3~8개 권장 (현재 {len(spec['steps'])})")
    for t in spec["troubleshooting"]:
        if not (t.get("problem") and t.get("solution")):
            errs.append(f"{spec['id']}: troubleshooting 항목은 problem/solution 필요")
    return errs

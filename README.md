# FLY AI 기초 실습 프로젝트 (강사용 소스)

실습 33개 / 총 520분. 강의 슬라이드 `FLY_AI_기초_강의교안.pptx`의 실습 슬라이드와 `guides/`의 가이드는 모두 `lab_specs/*.yaml` 한 곳에서 생성됩니다.

| 폴더 | 내용 |
|---|---|
| `lab_specs/` | 실습 스펙(단일 원본) |
| `lab_src/` | 정답 포함 소스 (percent 형식) |
| `labs/`, `solutions/` | 학습자용/정답 노트북 (자동 생성) |
| `guides/` | 실습 가이드 (자동 생성) |
| `datasets/`, `labenv/` | 데이터, 공통 헬퍼 |

## 학습자 템플릿 저장소 만들기
```bash
python tools/export_student_template.py   # dist/student-template 생성 (정답·스펙 제외)
cd dist/student-template && git init && git add -A && git commit -m "init"
gh repo create <org>/fly-ai-basic-labs --private --source . --push
gh repo edit <org>/fly-ai-basic-labs --template   # Template repository 활성화
```
교육생은 "Use this template" → Codespaces 로 실행합니다.

## 수정 후 재생성/검증
```bash
python tools/build_notebooks.py && python tools/build_guides.py
PYTHONPATH=$PWD LAB_SMOKE=1 python tools/check_labs.py --run   # 스모크 실행
```
실습을 고치면 강의 덱도 다시 빌드하세요 (`fly-ai-lecture-decks`).

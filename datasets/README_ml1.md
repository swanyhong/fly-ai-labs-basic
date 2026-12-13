# 챕터 5 (머신러닝 I) 데이터셋 출처 (접두사 `ml1_`)

| 파일 | 설명 | 출처 / 라이선스 |
|---|---|---|
| `ml1_penguins.csv` | 펭귄 344행 × 7컬럼 (`sns.load_dataset("penguins")` 와 동일, sex 는 FEMALE/MALE 대문자) | https://github.com/mwaskom/seaborn-data (원본: Palmer Station LTER, Gorman et al. 2014, CC0) |
| `ml1_winequality.csv` | 와인 3,200행 × 13컬럼 (레드 1,599행 전체 + 화이트 1,601행 무작위 추출(seed 42), 마지막 컬럼 `label` = red/white) | UCI Wine Quality (Cortez et al., 2009, CC BY 4.0). 사본: https://github.com/shrikant-temburwar/Wine-Quality-Dataset |

교재의 `winequality.csv` 원본을 구할 수 없어 UCI 원본으로 재구성했다. 중복 행 수(356)와 중복 제거 후 행 수(2,844)는 교재(492 / 2,708)와 다르다.
iris, breast_cancer 는 scikit-learn 내장 데이터(`load_iris`, `load_breast_cancer`)를 사용한다.

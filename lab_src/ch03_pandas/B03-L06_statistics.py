# %% [markdown]
# # B03-L06 · 타이타닉 통계 계산
#
# **목표**: `count`, `value_counts`, `unique`, `nunique`, `mean`, `std`, `var`, `sum`, `min`, `max`, `sort_values` 로 데이터를 요약한다.
# **소요시간**: 10분

# %%
import numpy as np
import pandas as pd
from labenv import data_path

titanic = pd.read_csv(data_path("pd_titanic.csv"))
titanic.head()

# %% [markdown]
# ## Step 1. 개수와 범주 확인 (Practice 7-1)
# 교재의 `values_count()` 는 오타이며 올바른 이름은 `value_counts()` 이다.
# Pandas 3.x 에서는 결과 Series 의 이름이 `count` 이다.

# %%
# TODO-START: 컬럼별 비결측 개수를 cnt 에 저장
cnt = titanic.count()
# TODO-END
print(cnt)
assert cnt["Age"] == 714 and cnt["Cabin"] == 204

# %%
# TODO-START: Sex 컬럼의 범주별 개수를 sex_counts 에 저장
sex_counts = titanic["Sex"].value_counts()
# TODO-END
print(sex_counts)
assert sex_counts["male"] == 577 and sex_counts["female"] == 314

# %%
print(titanic["Sex"].unique())
print(titanic["Embarked"].unique())          # nan 도 하나의 값으로 나온다
print(titanic["Embarked"].nunique(), titanic["Embarked"].nunique(dropna=False))

# %% [markdown]
# ## Step 2. 통계값 (Practice 7-2)

# %%
# TODO-START: 수치형 컬럼들의 평균을 means 에 저장 (numeric_only=True)
means = titanic.mean(numeric_only=True)
# TODO-END
print(means)
assert round(means["Age"], 2) == 29.70

# %%
# TODO-START: 여성(Sex=='female') 승객의 Age 평균을 f_age 에 저장
f_age = titanic.loc[titanic["Sex"] == "female", "Age"].mean()
# TODO-END
print(f_age)
assert round(f_age, 2) == 27.92

# %%
# %% [markdown]
# ## Step 3. 표준편차 · 분산 · 합계 · 최대/최소

# %%
s, v = titanic["Age"].std(), titanic["Age"].var()
print("std :", s, "var :", v)
assert abs(s**2 - v) < 1e-9          # 분산 = 표준편차의 제곱
print("sum :", titanic["Age"].sum())
print("Min :", titanic["Age"].min(), "Max :", titanic["Age"].max())

# %% [markdown]
# ## Step 4. 정렬

# %%
# TODO-START: Age 내림차순으로 정렬한 결과를 oldest 에 저장
oldest = titanic.sort_values(by="Age", ascending=False)
# TODO-END
print(oldest[["Name", "Age"]].head())
assert oldest["Age"].iloc[0] == 80.0

# %% [markdown]
# ## 정리 / 생각해 보기
# 1. `count()` 와 `len(df)` 의 차이는?
# 2. `unique()` 와 `nunique()` 는 각각 무엇을 돌려주는가?

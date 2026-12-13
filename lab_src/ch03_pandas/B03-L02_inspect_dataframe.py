# %% [markdown]
# # B03-L02 · DataFrame 정보 확인하기
#
# **목표**: `shape`, `dtypes`, `columns`, `index`, `info()`, `describe()`, `head()`, `tail()` 로 데이터의 구조와 요약을 파악한다.
# **소요시간**: 15분

# %%
import numpy as np
import pandas as pd
from labenv import data_path

titanic = pd.read_csv(data_path("pd_titanic.csv"))

# %% [markdown]
# ## Step 1. 속성 확인
# 속성(attribute)은 괄호 없이 쓴다. (Practice 3-1)
# Pandas 3.x 에서는 문자열 컬럼의 dtype 이 `object` 가 아니라 `str` 로 표시된다.

# %%
# TODO-START: titanic 의 shape 를 shp 에 저장
shp = titanic.shape
# TODO-END
print("shape :", shp)
print(titanic.dtypes)
assert shp == (891, 12)

# %% [markdown]
# ## Step 2. info() 로 결측 확인
# `Non-Null Count` 가 전체 행 수(891)보다 작은 컬럼이 결측치가 있는 컬럼이다.

# %%
titanic.info()

# %%
# TODO-START: Non-Null 개수가 891 보다 작은 컬럼 이름 리스트를 has_na 에 저장 (count() 활용)
has_na = titanic.columns[titanic.count() < len(titanic)].to_list()
# TODO-END
print(has_na)
assert has_na == ["Age", "Cabin", "Embarked"]

# %% [markdown]
# ## Step 3. 인덱스와 컬럼명

# %%
print(titanic.index)
print(titanic.columns)
# TODO-START: 컬럼명을 파이썬 리스트로 만들어 cols 에 저장
cols = titanic.columns.to_list()
# TODO-END
assert len(cols) == 12 and cols[0] == "PassengerId"

# %% [markdown]
# ## Step 4. describe(), head(), tail()
# `describe()` 는 기본적으로 수치형 컬럼만 요약한다. `include='all'` 이면 문자열 컬럼도 포함한다.

# %%
# TODO-START: 수치형 컬럼의 요약 통계를 desc 에 저장
desc = titanic.describe()
# TODO-END
print(desc)
assert desc.loc["count", "Age"] == 714

# %%
print(titanic.head())
print(titanic.tail(3))
titanic.describe(include="all").T.head(8)

# %% [markdown]
# ## 정리 / 생각해 보기
# 1. `shape`, `columns` 는 괄호가 없는데 `head()`, `info()` 는 왜 괄호가 있을까?
# 2. `describe()` 의 `count` 가 컬럼마다 다른 이유는?

# %% [markdown]
# # B03-L04 · 인덱싱과 슬라이싱 (loc / iloc / 조건 / select_dtypes)
#
# **목표**: `loc`(라벨)·`iloc`(위치)·불리언 조건으로 행과 열을 추출하고 `select_dtypes()` 로 자료형별 컬럼을 고른다.
# **소요시간**: 20분

# %%
import numpy as np
import pandas as pd

x = [["Jackson", 68, True, 0.82, "A"],
     ["Liam", 74, True, 1.1, "B"],
     ["Emma", 52, False, 0.89, "C"],
     ["James", 78, True, 0.91, "C"],
     ["Ava", 54, False, 0.73, "B"],
     ["Henry", 69, True, 0.78, "C"]]
df = pd.DataFrame(x, columns=["Name", "Weight", "Option", "Rate", "Type"])
df

# %% [markdown]
# ## Step 1. loc 로 행/열 슬라이싱 (Practice 5-1)
# `loc` 의 슬라이스는 **끝 라벨을 포함**한다. `df.loc[2:4]` 는 2, 3, 4 행이다.

# %%
# TODO-START: 2~4행의 모든 컬럼을 rows 에 저장
rows = df.loc[2:4]
# TODO-END
print(type(rows), rows.shape)
assert rows.shape == (3, 5)

# %%
# TODO-START: 2~4행의 'Name','Weight' 두 컬럼(DataFrame)을 sub 에, 'Weight' 한 컬럼(Series)을 w 에 저장
sub = df.loc[2:4, ["Name", "Weight"]]
w = df.loc[2:4, "Weight"]
# TODO-END
print(type(sub), type(w))
assert isinstance(sub, pd.DataFrame) and isinstance(w, pd.Series)
assert w.to_list() == [52, 78, 54]

# %% [markdown]
# ## Step 2. 조건으로 행 고르기 (Practice 5-2)
# 여러 조건은 `&`(and), `|`(or) 로 잇고 **각 조건을 괄호로 감싼다**. (`and` / `or` 는 사용할 수 없다.)

# %%
# TODO-START: Rate 가 0.8 보다 큰 행의 Weight, Rate, Type 컬럼을 high 에 저장
high = df.loc[df["Rate"] > 0.8, ["Weight", "Rate", "Type"]]
# TODO-END
print(high)
assert len(high) == 4

# %%
opt = df.loc[df["Option"] == True]  # noqa: E712  (df[df['Option']] 와 같다)
# TODO-START: Rate > 0.8 이고 Option 이 True 인 행을 both 에 저장
both = df.loc[(df["Rate"] > 0.8) & (df["Option"] == True), :]  # noqa: E712
# TODO-END
print(both)
assert both["Name"].to_list() == ["Jackson", "Liam", "James"]

# %% [markdown]
# ## Step 3. iloc 로 위치 지정 (Practice 5-3)
# `iloc` 의 슬라이스는 파이썬 리스트처럼 **끝 위치를 포함하지 않는다**.

# %%
# TODO-START: 2~3행(위치), 1번~마지막 직전 열을 iloc 로 추출해 pos 에 저장
pos = df.iloc[2:4, 1:-1]
# TODO-END
print(pos)
assert pos.shape == (2, 3)
assert pos.columns.to_list() == ["Weight", "Option", "Rate"]

# %% [markdown]
# ## Step 4. select_dtypes (Practice 5-4)

# %%
df.info()

# %%
# TODO-START: 수치형('number') 컬럼만 nums 에 저장
nums = df.select_dtypes(include=["number"])
# TODO-END
print(nums.columns.to_list())
assert nums.columns.to_list() == ["Weight", "Rate"]   # bool 은 number 가 아니다

# %%
# Pandas 3.x 에서 문자열 컬럼은 dtype 'str' 이다.
print(df.select_dtypes(include=["str"]).columns.to_list())
print(df.select_dtypes(include=["bool"]).columns.to_list())

# %% [markdown]
# ## 정리 / 생각해 보기
# 1. `df.loc[2:4]` 와 `df.iloc[2:4]` 의 행 수가 다른 이유는?
# 2. 조건식에서 `(df['Rate'] > 0.8) & (df['Option'])` 처럼 괄호를 빼먹으면 어떤 오류가 날까?

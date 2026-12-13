# %% [markdown]
# # B03-L03 · 결측치 확인과 처리
#
# **목표**: `isna()`·`sum()` 으로 결측치를 세고, `dropna()`·`fillna()` 로 처리하며 Pandas 3.x 에서의 `inplace` 주의점을 이해한다.
# **소요시간**: 15분

# %%
import numpy as np
import pandas as pd


def make_df():
    z = [["Jackson", 68, True, np.nan, "A"],
         ["Liam", 74, True, 1.1, "A"],
         ["Emma", np.nan, False, 0.89, "C"],
         ["James", 78, np.nan, 0.91, "C"],
         ["Ava", 54, False, 0.73, "C"],
         ["Henry", 69, True, np.nan, "C"]]
    return pd.DataFrame(data=z, columns=["Name", "Weight", "Option", "Rate", "Type"])


df = make_df()
df

# %% [markdown]
# ## Step 1. 결측치 확인 (Practice 4-1)
# 교재의 `np.NaN` 은 NumPy 2.x 에서 삭제되었다. 반드시 `np.nan` 을 쓴다.

# %%
# TODO-START: 컬럼별 결측치 개수를 na_count 에 저장 (isna().sum())
na_count = df.isna().sum()
# TODO-END
print(na_count)
assert na_count["Rate"] == 2 and na_count["Weight"] == 1 and na_count["Name"] == 0

# %% [markdown]
# ## Step 2. dropna() 와 fillna() (Practice 4-2)
# 원본은 바뀌지 않고 새 DataFrame 이 반환된다.

# %%
# TODO-START: 결측치가 하나라도 있는 행을 제거한 결과를 dropped 에 저장
dropped = df.dropna()
# TODO-END
print(dropped)
assert len(dropped) == 2 and len(df) == 6

# %%
# TODO-START: 모든 결측치를 0 으로 채운 결과를 filled0 에 저장
filled0 = df.fillna(0)
# TODO-END
print(filled0)
assert filled0.isna().sum().sum() == 0

# %% [markdown]
# ## Step 3. 특정 컬럼을 평균으로 채우기
# 교재의 `df['Weight'].fillna(m, inplace=True)` 는 Pandas 3.x (Copy-on-Write) 에서 **원본이 바뀌지 않는다**.
# 아래에서 직접 확인하고, 올바른 방법으로 고친다.

# %%
m = df["Weight"].mean()
print("mean :", m)
bad = make_df()
bad["Weight"].fillna(m, inplace=True)   # ChainedAssignmentError 경고 발생
print("교재 방식 후 결측 개수:", bad["Weight"].isna().sum())

# %%
# TODO-START: 대입 방식으로 df['Weight'] 의 결측치를 평균 m 으로 채우기
df["Weight"] = df["Weight"].fillna(m)
# TODO-END
print(df)
assert df["Weight"].isna().sum() == 0
assert bad["Weight"].isna().sum() == 1  # 교재 방식은 효과가 없었다

# %% [markdown]
# ## Step 4. inplace 의 의미 (Practice 4-3)
# `inplace=True` 는 `None` 을 반환하고 원본을 바꾼다. 그러나 Pandas 3.x 에서는 `dropna(inplace=True)` 등에 deprecation 경고가
# 나오므로 새 변수에 대입하는 방식을 권장한다.

# %%
df3 = make_df()
# TODO-START: inplace 없이 dropna 결과를 clean 에 저장
clean = df3.dropna()
# TODO-END
print(len(df3), len(clean))
assert len(df3) == 6 and len(clean) == 2

# %%
import warnings

with warnings.catch_warnings():
    warnings.simplefilter("ignore")
    ret = df3.dropna(inplace=True)
print("반환값:", ret, "/ 원본 행 수:", len(df3))
assert ret is None and len(df3) == 2

# %% [markdown]
# ## 정리 / 생각해 보기
# 1. `df.isna().sum()` 에서 `sum()` 이 결측 개수를 세어 주는 이유는? (True=1)
# 2. `df.fillna(0)` 을 `Option` 컬럼에 적용하면 의미상 어떤 문제가 있을 수 있을까?

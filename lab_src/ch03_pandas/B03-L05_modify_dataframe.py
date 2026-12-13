# %% [markdown]
# # B03-L05 · DataFrame 변경: 컬럼 추가/삭제/이름/값/자료형
#
# **목표**: 컬럼 추가·이름 변경·값 수정·삭제와 `to_numeric()`/`astype()` 형 변환을 수행하고 Pandas 3.x 의 Copy-on-Write 동작을 이해한다.
# **소요시간**: 15분

# %%
import numpy as np
import pandas as pd

x = [["Jackson", 68, True],
     ["Liam", 74, True],
     ["Emma", 52, False],
     ["James", 78, True],
     ["Ava", 54, False],
     ["Henry", 69, True]]
df = pd.DataFrame(x, columns=["Name", "Weight", "Option"])
df

# %% [markdown]
# ## Step 1. 컬럼 추가와 이름 변경 (Practice 6-1)

# %%
# TODO-START: 모든 값이 'A' 인 'Type' 컬럼을 추가
df["Type"] = "A"
# TODO-END
print(df.columns.to_list())
assert "Type" in df.columns

# %%
# TODO-START: 'Type' 을 'Grade' 로 바꾼 새 DataFrame 을 df 에 다시 대입 (rename + columns=)
df = df.rename(columns={"Type": "Grade"})
# TODO-END
print(df.columns.to_list())
assert df.columns.to_list() == ["Name", "Weight", "Option", "Grade"]

# %%
df.columns = ["A", "B", "C", "D"]   # 전체 컬럼명 한 번에 변경 (개수가 같아야 함)
print(df.columns.to_list())

# %% [markdown]
# ## Step 2. 값 변경과 컬럼 삭제 (Practice 6-2)

# %%
x = [["Jackson", 68, True, 0.82, "A"],
     ["Liam", 74, True, 1.1, "B"],
     ["Emma", 52, False, 0.89, "C"],
     ["James", 78, True, 0.91, "C"],
     ["Ava", 54, False, 0.73, "B"],
     ["Henry", 69, True, 0.78, "C"]]
df = pd.DataFrame(x, columns=["Name", "Weight", "Option", "Rate", "Type"])

# TODO-START: 1번 행의 Weight 를 100 으로 변경 (loc[행, 열] = 값)
df.loc[1, "Weight"] = 100
# TODO-END
assert df.loc[1, "Weight"] == 100

# %%
# TODO-START: Option 이 False 인 행의 Type 을 np.nan 으로 변경
df.loc[df["Option"] == False, "Type"] = np.nan  # noqa: E712
# TODO-END
print(df)
assert df["Type"].isna().sum() == 2

# %%
# TODO-START: 'Option', 'Weight' 컬럼을 삭제한 결과를 df 에 대입 (drop, axis=1)
df = df.drop(["Option", "Weight"], axis=1)
# TODO-END
print(df.columns.to_list())
assert df.columns.to_list() == ["Name", "Rate", "Type"]

# %% [markdown]
# ## Step 3. Copy-on-Write: 슬라이스를 바꿔도 원본은 그대로
# Pandas 3.x 에서는 부분 추출 결과가 항상 복사본처럼 동작한다. 원본을 바꾸려면 원본에 `loc` 로 직접 대입한다.

# %%
base = pd.DataFrame(x, columns=["Name", "Weight", "Option", "Rate", "Type"])
part = base[base["Rate"] > 0.8]
part.loc[:, "Rate"] = 0.0
print(base["Rate"].to_list())
assert base["Rate"].to_list() == [0.82, 1.1, 0.89, 0.91, 0.73, 0.78]

# %% [markdown]
# ## Step 4. 자료형 변경 (Practice 6-3)
# 숫자가 문자열로 저장된 컬럼을 `to_numeric()` 으로 숫자로, `astype(str)` 으로 다시 문자열로 바꾼다.

# %%
df = pd.DataFrame({
    "Weight": ["68", "74", "52", "78", "54", "69"],
    "Option": [True, True, False, True, False, True],
    "Rate": [0.82, 1.1, 0.89, 0.91, 0.73, 0.78],
    "Type": ["A", "B", "C", "C", "B", "C"],
})
print(df["Weight"].dtype)   # Pandas 3.x: str
# TODO-START: Weight 를 pd.to_numeric 으로 숫자형으로 변환해 같은 컬럼에 대입
df["Weight"] = pd.to_numeric(df["Weight"])
# TODO-END
assert df["Weight"].dtype == "int64"
print(df.dtypes)

# %%
# TODO-START: Weight 를 astype(str) 로 문자열로 되돌리기
df["Weight"] = df["Weight"].astype(str)
# TODO-END
print(df.dtypes)
assert pd.api.types.is_string_dtype(df["Weight"])
df.info()

# %% [markdown]
# ## 정리 / 생각해 보기
# 1. `df.rename(..., inplace=True)` 대신 `df = df.rename(...)` 을 쓰는 이유는?
# 2. `to_numeric()` 에 숫자로 바꿀 수 없는 문자열이 있으면? (`errors='coerce'` 를 찾아보자)

# %% [markdown]
# # B03-L01 · Series / DataFrame 만들고 파일 읽기
#
# **목표**: 리스트·딕셔너리로 `Series` 와 `DataFrame` 을 만들고, CSV/Excel 파일에서 `DataFrame` 을 읽는다.
# **소요시간**: 10분

# %%
import io

import numpy as np
import pandas as pd
from labenv import data_path

print(pd.__version__)

# %% [markdown]
# ## Step 1. Series 만들기
# 리스트로 `Series` 를 만들고 `index` 를 지정해 본다. (Practice 2-1)

# %%
# TODO-START: [1, 2, 3, 4] 로 name='A' 인 Series sr 생성
sr = pd.Series([1, 2, 3, 4], name="A")
# TODO-END
print(type(sr), sr.dtype)
print(sr)

# %%
# TODO-START: index 를 ['A','B','C','D'] 로 지정한 Series sr2 생성
sr2 = pd.Series([1, 2, 3, 4], index=["A", "B", "C", "D"])
# TODO-END
print(sr2)
assert list(sr2.index) == ["A", "B", "C", "D"]
assert sr2["C"] == 3

# %% [markdown]
# ## Step 2. DataFrame 만들기 (2차원 리스트 / 딕셔너리)
# 2차원 리스트는 `columns=` 로 열 이름을, 딕셔너리는 키가 열 이름이 된다. (Practice 2-2)

# %%
x = [["Jackson", 68, True, 1.5, "A"],
     ["Liam", 74, True, 1.1, "A"],
     ["Emma", 20, False, 0.89, "C"]]
# TODO-START: x 로 columns=['Name','Weight','Option','Etc','Type'] 인 df 생성
df = pd.DataFrame(x, columns=["Name", "Weight", "Option", "Etc", "Type"])
# TODO-END
print(df.shape)
print(df)
assert df.shape == (3, 5)

# %%
data = {
    "Name": ["Jackson", "Emma", "Noah", "James"],
    "Weight": [68, 74, 77, 78],
    "Option": [True, True, False, False],
    "Rate": [0.21, 1.1, 0.89, 0.91],
    "Type": ["A", "A", "C", "C"],
}
# TODO-START: 딕셔너리 data 로 df2 생성
df2 = pd.DataFrame(data)
# TODO-END
print(df2.shape)
assert df2.shape == (4, 5)

# %% [markdown]
# ## Step 3. CSV 파일 읽기
# 타이타닉 데이터(`pd_titanic.csv`, 교재의 `titanic.csv` 와 같은 12개 컬럼)를 읽는다. (Practice 2-3)

# %%
# TODO-START: data_path("pd_titanic.csv") 를 read_csv 로 읽어 titanic 에 저장
titanic = pd.read_csv(data_path("pd_titanic.csv"))
# TODO-END
print(type(titanic), titanic.shape)
assert titanic.shape == (891, 12)

# %% [markdown]
# ## Step 4. Excel 파일 읽고 쓰기
# Excel 은 `openpyxl` 이 필요하다. 파일 대신 메모리 버퍼(`BytesIO`)에 저장했다가 다시 읽어 본다.

# %%
try:
    buf = io.BytesIO()
    titanic.to_excel(buf, sheet_name="Sheet1", index=False)
    buf.seek(0)
    t_xlsx = pd.read_excel(buf, sheet_name="Sheet1", engine="openpyxl")
    print(t_xlsx.shape)
    assert t_xlsx.shape == titanic.shape
except ImportError as e:
    print("openpyxl 미설치 -> `pip install openpyxl` 후 다시 실행:", e)

# %% [markdown]
# ## 정리 / 생각해 보기
# 1. `Series` 와 `DataFrame` 의 차이는? DataFrame 의 한 열을 꺼내면 어떤 타입인가?
# 2. `Series` 에 `index` 를 지정하지 않으면 어떤 인덱스가 붙는가?

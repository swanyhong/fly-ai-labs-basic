# %% [markdown]
# # B04-L03 · 히트맵으로 상관계수와 결측치 표현
#
# **목표**: `corr()` 결과와 `isnull()` 결과를 `heatmap()` 으로 시각화한다.
# **소요시간**: 10분

# %%
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from labenv import data_path

tips = pd.read_csv(data_path("tips.csv"))

# %% [markdown]
# ## Step 1. 수치형 컬럼 선택과 상관계수

# %%
# TODO-START: tips 에서 수치형 컬럼만 select_dtypes 로 골라 df 에 저장
df = tips.select_dtypes(["number"])
# TODO-END
print(df.columns.tolist())

# %%
# TODO-START: df.corr() 결과를 corr 에 저장
corr = df.corr()
# TODO-END
corr
assert corr.shape == (3, 3)

# %% [markdown]
# ## Step 2. heatmap 그리기
# `annot=True` 는 숫자 표시, `cmap` 은 컬러맵이다.

# %%
# TODO-START: corr 를 annot=True, cmap='viridis' 로 heatmap 그리기
sns.heatmap(corr, annot=True, cmap="viridis")
# TODO-END
plt.show()

# %% [markdown]
# ## Step 3. 결측치 지도
# Titanic 에서 `isnull()` 은 True/False 행렬이며 True(노란색)가 결측이다.
# 이 저장소의 titanic.csv 는 seaborn 판이라 `Ticket`/`Cabin` 대신 `deck` 컬럼이 있다.

# %%
titanic = pd.read_csv(data_path("titanic.csv"))
titanic.columns = titanic.columns.str.lower()
cabin_col = "deck" if "deck" in titanic.columns else "cabin"
df2 = titanic[["survived", "pclass", "sex", "age", "fare", cabin_col]]
# TODO-START: df2.isnull() 을 heatmap 으로 그리기 (yticklabels=False, cbar=False, cmap='viridis')
sns.heatmap(df2.isnull(), yticklabels=False, cbar=False, cmap="viridis")
# TODO-END
plt.show()
assert df2["age"].isnull().sum() > 0

# %% [markdown]
# ## 정리 / 생각해 보기
# 1. 상관계수 히트맵의 대각선이 모두 1인 이유는?
# 2. 결측이 가장 많은 컬럼은 무엇이며 어떻게 처리하겠는가?

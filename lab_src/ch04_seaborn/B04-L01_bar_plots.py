# %% [markdown]
# # B04-L01 · countplot 과 barplot 으로 막대그래프 그리기
#
# **목표**: `countplot()` 으로 범주별 개수를, `barplot()` 으로 범주별 평균(대표값)을 그리고 두 함수의 차이를 설명한다.
# **소요시간**: 15분

# %%
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from labenv import data_path

sns.set_theme()
print(sns.__version__)

# %% [markdown]
# ## Step 1. 데이터 준비
# `tips.csv` 를 읽어 처음 10행을 확인한다.

# %%
# TODO-START: pd.read_csv 로 data_path("tips.csv") 를 읽어 tips 에 저장
tips = pd.read_csv(data_path("tips.csv"))
# TODO-END
tips.head(10)

# %%
assert tips.shape == (244, 7)

# %% [markdown]
# ## Step 2. countplot 으로 요일별 개수 세기
# 범주형 컬럼 `day` 를 `x` 로 주면 항목별 개수가 막대 높이가 된다.

# %%
# TODO-START: sns.countplot 으로 x='day' 막대그래프 그리기
sns.countplot(data=tips, x="day")
# TODO-END
plt.show()

# %% [markdown]
# ## Step 3. value_counts() 와 비교, hue 로 나누기
# Pandas 3.x 에서 `value_counts()` 결과의 이름(name)은 `count` 이다.

# %%
# TODO-START: tips['day'] 의 value_counts() 를 구해 counts 에 저장
counts = tips["day"].value_counts()
# TODO-END
print(counts)
assert counts["Sat"] == 87

# %%
sns.countplot(data=tips, x="day", hue="smoker")
plt.show()

# %% [markdown]
# ## Step 4. barplot 은 평균을 그린다
# `y` 값의 평균이 막대 높이, 막대 위 검은 선은 95% 신뢰구간(`errorbar`)이다.

# %%
sns.barplot(data=tips, x="sex", y="tip")
plt.show()

# %%
# TODO-START: sex 별 tip 평균을 groupby 로 계산해 mean_tip 에 저장
mean_tip = tips.groupby("sex")["tip"].mean()
# TODO-END
print(mean_tip)
assert abs(mean_tip["Male"] - 3.0896) < 1e-3

# %% [markdown]
# ## Step 5. estimator 와 errorbar 바꾸기
# `estimator` 로 막대 높이 계산 함수를, `errorbar=None` 으로 오차 막대 제거를 지정한다.

# %%
# TODO-START: estimator=np.median, errorbar=None 으로 sex 별 tip 중앙값 barplot 그리기
sns.barplot(data=tips, x="sex", y="tip", estimator=np.median, errorbar=None)
# TODO-END
plt.show()
print(tips.groupby("sex")["tip"].median())

# %% [markdown]
# ## 정리 / 생각해 보기
# 1. `countplot` 과 `barplot` 은 막대 높이가 무엇을 나타내는가?
# 2. 평균과 중앙값 막대의 높이가 다른 이유는 무엇일까?
# 3. Seaborn 0.13 에서 `ci=95` 는 어떤 인자로 대체되었나?

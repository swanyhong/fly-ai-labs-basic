# %% [markdown]
# # B04-L02 · 히스토그램·박스플롯·바이올린플롯으로 분포 보기
#
# **목표**: `histplot`/`displot`, `boxplot`, `violinplot` 으로 연속형 데이터의 분포와 그룹별 차이를 시각화한다.
# **소요시간**: 15분

# %%
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from labenv import data_path

sns.set_theme()
tips = pd.read_csv(data_path("tips.csv"))

# %% [markdown]
# ## Step 1. histplot 과 bins, kde
# 연속형 `total_bill` 을 구간(bin)으로 나누어 개수를 센다.

# %%
# TODO-START: total_bill 의 histplot 을 bins=10, kde=True 로 그리기
sns.histplot(data=tips, x="total_bill", bins=10, kde=True)
# TODO-END
plt.show()

# %% [markdown]
# ## Step 2. displot (figure-level)
# `displot` 은 `col` 로 그룹별 서브플롯을 만든다. 반환값은 `FacetGrid` 이다.

# %%
# TODO-START: displot 으로 total_bill 을 kde=True, col='time' 으로 그리고 g 에 저장
g = sns.displot(data=tips, x="total_bill", kde=True, col="time")
# TODO-END
plt.show()
assert isinstance(g, sns.FacetGrid)

# %% [markdown]
# ## Step 3. boxplot
# 박스는 1사분위~3사분위, 가운데 선은 중앙값, 점은 이상치(outlier)이다.

# %%
sns.boxplot(x=tips["total_bill"])
plt.show()

# %%
# TODO-START: x='smoker', y='total_bill' 그룹별 boxplot 그리기
ax = sns.boxplot(data=tips, x="smoker", y="total_bill")
# TODO-END
plt.show()
assert isinstance(ax, plt.Axes)

# %% [markdown]
# ## Step 4. violinplot 과 hue
# 폭이 넓을수록 해당 값 근처에 데이터가 많다.

# %%
sns.violinplot(data=tips, x="smoker", y="total_bill")
plt.show()

# %%
# TODO-START: hue='sex' 를 추가한 violinplot 그리기
ax = sns.violinplot(data=tips, x="smoker", y="total_bill", hue="sex")
# TODO-END
plt.show()
assert ax.get_legend() is not None

# %% [markdown]
# ## 정리 / 생각해 보기
# 1. `histplot` 과 `displot` 의 차이(axes-level vs figure-level)는?
# 2. 박스플롯에서 보이지 않고 바이올린에서만 보이는 정보는?
# 3. `bins` 를 너무 작게/크게 하면 어떻게 보이는가?

# %% [markdown]
# # B04-L04 · FacetGrid 와 pairplot
#
# **목표**: 그룹별 서브플롯(`FacetGrid`)과 컬럼 조합 전체(`pairplot`)를 그린다.
# **소요시간**: 15분

# %%
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from labenv import data_path

tips = pd.read_csv(data_path("tips.csv"))

# %% [markdown]
# ## Step 1. FacetGrid + scatterplot
# `row`/`col` 로 그룹을 나누고 `map` 으로 같은 그래프를 각 칸에 그린다.

# %%
# TODO-START: FacetGrid(tips, col='time', row='sex') 를 만들어 g 에 저장
g = sns.FacetGrid(tips, col="time", row="sex")
# TODO-END
# TODO-START: g.map 으로 scatterplot 에 "total_bill", "tip" 전달
g.map(sns.scatterplot, "total_bill", "tip")
# TODO-END
plt.show()
assert g.axes.shape == (2, 2)

# %% [markdown]
# ## Step 2. FacetGrid + histplot
# `histplot` 처럼 `x=` 키워드가 필요한 함수는 `map_dataframe` 을 쓴다.

# %%
g = sns.FacetGrid(tips, col="time", row="sex")
# TODO-START: g.map_dataframe 으로 histplot(x='total_bill') 그리기
g.map_dataframe(sns.histplot, x="total_bill")
# TODO-END
plt.show()

# %% [markdown]
# ## Step 3. iris 데이터와 pairplot
# 대각선에는 히스토그램, 나머지에는 산점도가 그려진다.

# %%
# TODO-START: iris.csv 를 읽어 iris 에 저장
iris = pd.read_csv(data_path("iris.csv"))
# TODO-END
iris.head()
assert iris.shape == (150, 5)

# %%
sns.set_style("white")
# TODO-START: species 로 색을 나눠 pairplot 그리기 (결과를 pg 에 저장)
pg = sns.pairplot(iris, hue="species")
# TODO-END
plt.show()
assert pg.axes.shape == (4, 4)

# %% [markdown]
# ## 정리 / 생각해 보기
# 1. `map` 과 `map_dataframe` 은 언제 구분해서 쓰는가?
# 2. pairplot 에서 세 종을 가장 잘 구분하는 변수 쌍은?

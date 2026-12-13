# %% [markdown]
# # B02-L03 · Figure 크기와 여러 개의 그래프
#
# **목표**: Figure/Axes 구조를 이해하고, `figsize`, `gcf()`, `subplot()`, `subplots()` 로 여러 그래프를 배치한다.
#
# **소요시간**: 15분

# %%
import numpy as np
import matplotlib.pyplot as plt

plt.style.use("default")

# %% [markdown]
# ## Step 1. figure(figsize) 로 크기 지정 (Practice 5-1)
#
# Figure 는 전체 도화지, Axes 는 그 안의 개별 그래프, Axis 는 x/y 축이다.
# 크기는 `plt.figure(figsize=(가로, 세로))` (인치) 또는 `plt.gcf().set_size_inches()` 로 정한다.

# %%
x = np.arange(1, 30)
y = np.log(x)
# TODO-START: plt.figure(figsize=(8, 6)) 을 먼저 만든 뒤 plot(x, y)
plt.figure(figsize=(8, 6))
plt.plot(x, y)
# TODO-END
assert tuple(plt.gcf().get_size_inches()) == (8, 6)
plt.show()
plt.close("all")

# %% [markdown]
# ## Step 2. gcf() 로 크기 변경 (Practice 5-1)
#
# 이미 그려진 그래프의 Figure 는 `plt.gcf()` (get current figure) 로 얻는다.

# %%
plt.plot(x, y)
# TODO-START: fig = plt.gcf() 로 Figure 를 얻어 fig.set_size_inches(8, 6) 호출
fig = plt.gcf()
fig.set_size_inches(8, 6)
# TODO-END
assert tuple(fig.get_size_inches()) == (8, 6)
print("Figure:", type(fig).__name__, "/ Axes 수:", len(fig.axes))
plt.show()
plt.close("all")

# %% [markdown]
# ## Step 3. `subplot(row, col, index)` (Practice 6-1)
#
# index 는 **1부터** 시작하며 왼쪽 위 → 오른쪽으로 센다. 2x2 격자에 세 칸만 채우면 네 번째 칸은 비어 있다.

# %%
x = np.linspace(0, 10, 30)
y = np.sin(x)
z = np.cos(x)
plt.figure(figsize=(12, 8))
# TODO-START: subplot(2,2,1) 에 y 를 'r-', (2,2,2) 에 z 를 'g--', (2,2,3) 에 z 를 'b-.' 로 그리기
plt.subplot(2, 2, 1)
plt.plot(x, y, "r-")
plt.subplot(2, 2, 2)
plt.plot(x, z, "g--")
plt.subplot(2, 2, 3)
plt.plot(x, z, "b-.")
# TODO-END
assert len(plt.gcf().axes) == 3
plt.show()
plt.close("all")

# %% [markdown]
# ## Step 4. `subplots()` 와 Axes 배열 (Practice 6-2)
#
# `fig, ax = plt.subplots(2, 2)` 는 Figure 와 2x2 Axes 배열(`ax[행][열]`)을 반환한다.
# 이후에는 `plt.` 대신 `ax[i][j].plot()` 처럼 **Axes 의 메서드**를 호출한다(객체지향 방식).

# %%
fig, ax = plt.subplots(2, 2)
fig.set_size_inches(10, 8)
# TODO-START: ax[0][0], ax[0][1], ax[1][0] 에 각각 y 'r-', z 'g-', z 'b-' 를 그리기
ax[0][0].plot(x, y, "r-")
ax[0][1].plot(x, z, "g-")
ax[1][0].plot(x, z, "b-")
# TODO-END
assert ax.shape == (2, 2)
assert len(ax[1][1].lines) == 0 and len(ax[0][0].lines) == 1
plt.show()
plt.close("all")

# %% [markdown]
# 빈 칸 `ax[1][1]` 도 채우고 각 Axes 에 `set_title()` 을 달아 보자. 레이아웃이 겹치면 `layout="constrained"` 를 쓴다.

# %%
fig, ax = plt.subplots(2, 2, figsize=(10, 8), layout="constrained")
ax[0][0].plot(x, y, "r-")
ax[0][1].plot(x, z, "g-")
ax[1][0].plot(x, z, "b-")
ax[1][1].plot(x, y + z, "k-")
for a, t in zip(ax.flat, ["sin", "cos", "cos", "sin+cos"]):
    a.set_title(t)
plt.show()
plt.close("all")

# %% [markdown]
# ## 정리 / 생각해 보기
#
# 1. `plt.subplot(2, 2, 0)` 은 왜 오류가 날까?
# 2. `subplots(1, 3)` 의 반환 `ax` 는 몇 차원 배열일까? `subplots(1, 1)` 은?
# 3. `plt.` 방식과 `ax.` 방식은 각각 어떤 상황에 편리한가?

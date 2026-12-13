# %% [markdown]
# # B02-L02 · 범례·축 범위·눈금·색상
#
# **목표**: 범례(legend), 축 범위(`xlim`/`ylim`), 눈금(`xticks`/`yticks`)과 눈금 레이블, 색상 지정 방식 3가지를 익힌다.
#
# **소요시간**: 15분

# %%
import numpy as np
import matplotlib.pyplot as plt

plt.style.use("default")

# %% [markdown]
# ## Step 1. 범례 표시와 위치 (Practice 4-1)
#
# 선마다 `label=` 을 주고 `plt.legend()` 를 호출해야 범례가 나타난다. 위치는 `loc` 로 지정한다.

# %%
x = np.linspace(0, 10, 100)
y1 = np.sin(x)
y2 = np.sin(x + 0.5)
y3 = np.sin(x + 1)
# TODO-START: 각 선에 label='Sin A','Sin B','Sin C' 를 주고 plt.legend(loc='upper right') 호출
plt.plot(x, y1, "r--", label="Sin A")
plt.plot(x, y2, "b.", label="Sin B")
plt.plot(x, y3, "g-.", label="Sin C")
plt.legend(loc="upper right")
# TODO-END
leg = plt.gca().get_legend()
assert [t.get_text() for t in leg.get_texts()] == ["Sin A", "Sin B", "Sin C"]
plt.show()
plt.close("all")

# %% [markdown]
# ## Step 2. 축 범위 (Practice 4-2)
#
# 참고: 교재 예제는 `label` 을 주고도 `legend()` 를 호출하지 않아 범례가 보이지 않는다. 여기서는 호출해 확인한다.

# %%
x = np.linspace(0, 10, 100)
plt.plot(x, np.sin(x), "r--", label="Sin A")
# TODO-START: plt.xlim([2, 8]), plt.ylim([-1, 0.8]) 로 표시 범위 제한
plt.xlim([2, 8])
plt.ylim([-1, 0.8])
# TODO-END
plt.legend()
assert plt.gca().get_xlim() == (2, 8)
assert plt.gca().get_ylim() == (-1, 0.8)
plt.show()
plt.close("all")

# %% [markdown]
# ## Step 3. 눈금과 눈금 레이블 (Practice 4-3)

# %%
x = np.linspace(0, 10, 100)
y = np.sin(x)
plt.plot(x, y, "b-.", linewidth=3)
plt.xticks(np.arange(0, 10, 2))
plt.yticks(np.arange(-1.0, 1.1))
print("x 눈금:", plt.gca().get_xticks())
print("y 눈금:", plt.gca().get_yticks())
plt.show()
plt.close("all")

# %%
plt.plot(x, y, linewidth=3)
# TODO-START: x 눈금 [0,5,10] 에 labels=['Jan','Feb','Mar'], y 눈금 [-1,0,1] 에 labels=['min','ave','max']
plt.xticks([0, 5, 10], labels=["Jan", "Feb", "Mar"])
plt.yticks([-1, 0, 1], labels=["min", "ave", "max"])
# TODO-END
assert [t.get_text() for t in plt.gca().get_xticklabels()] == ["Jan", "Feb", "Mar"]
plt.show()
plt.close("all")

# %%
# 레이블 회전과 눈금 삭제
plt.plot(x, y, linewidth=3)
plt.xticks([0, 5, 10], labels=["Jan", "Feb", "Mar"], rotation=90)
plt.yticks([-1, 0, 1], labels=["min", "ave", "max"])
plt.show()
plt.close("all")

plt.plot(x, y, linewidth=3)
plt.xticks([])
plt.yticks([])
plt.show()
plt.close("all")

# %% [markdown]
# `plt.tick_params()` 로도 눈금을 숨길 수 있다. 눈금 *선*과 *레이블*을 따로 끌 수 있다는 점이 다르다.

# %%
plt.plot(x, y, linewidth=3)
plt.tick_params(axis="both", which="both", bottom=False, left=False, labelbottom=False, labelleft=False)
plt.show()
plt.close("all")

# %% [markdown]
# ## Step 4. 색상 지정 3가지 방법 (Practice 4-4)
#
# 1. Base color: `'r'`, `'k'` 등 한 글자
# 2. CSS color name: `'green'`, `'navy'`, `'tomato'`
# 3. Hex code: `'#524FA1'`

# %%
x = np.arange(10)
# TODO-START: color="r", color="green", color="#524FA1" 로 x, x+2, x+4 를 그리고 x+6 은 포맷 문자열 'k-' 로 그리기
plt.plot(x, x, color="r")
plt.plot(x, x + 2, color="green")
plt.plot(x, x + 4, color="#524FA1")
plt.plot(x, x + 6, "k-")
# TODO-END
from matplotlib.colors import to_hex

cols = [to_hex(ln.get_color()) for ln in plt.gca().lines]
print(cols)
assert cols[2] == "#524fa1" and cols[3] == "#000000"
plt.show()
plt.close("all")

# %% [markdown]
# ## 정리 / 생각해 보기
#
# 1. `label` 만 주고 `legend()` 를 호출하지 않으면 어떻게 되는가?
# 2. `xlim([2, 8])` 은 데이터를 잘라내는가, 보는 창만 바꾸는가?
# 3. 세 가지 색상 지정 방식 중 브랜드 색상을 정확히 맞추려면 어느 것이 적합한가?

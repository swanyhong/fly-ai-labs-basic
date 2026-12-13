# %% [markdown]
# # B01-L04 · 배열 생성 함수
#
# **목표**: `arange`, `linspace`, `zeros`, `ones`, `full`, `*_like` 의 차이를 코드로 확인하고 용도에 맞게 선택한다.
#
# **소요 시간**: 15분

# %%
import numpy as np
from labenv import SMOKE

# %% [markdown]
# ## Step 1. arange() — 간격으로 만들기
#
# `np.arange(시작, 끝, 간격)`: 끝은 **포함하지 않고**, 간격이 소수여도 되며 음수면 감소합니다.

# %%
x = np.arange(0, 10)
# TODO-START: 0 이상 10 미만을 0.5 간격으로 y, 10 부터 1 까지 감소하는 z 를 만드세요
y = np.arange(0, 10, 0.5)
z = np.arange(10, 0, -1)
# TODO-END
print(x)
print(y)
print(z)
assert len(x) == 10 and len(y) == 20 and z[0] == 10 and z[-1] == 1

# %% [markdown]
# ## Step 2. linspace() — 개수로 만들기
#
# `np.linspace(시작, 끝, 개수)`: **끝을 포함**하여 균일 간격으로 개수만큼 채웁니다.

# %%
# TODO-START: 0~10 을 5개, 0~1 을 5개로 나눈 배열 lx, ly 를 만드세요
lx = np.linspace(0, 10, 5)
ly = np.linspace(0, 1, 5)
# TODO-END
print(lx)
print(ly)
assert lx.tolist() == [0, 2.5, 5, 7.5, 10] and ly[-1] == 1.0

# %% [markdown]
# ## Step 3. zeros / ones / full
#
# 2차원 이상은 **튜플**로 shape 를 줍니다. `np.zeros(2, 4)` 는 오류입니다(두 번째 인수는 dtype 자리).

# %%
# TODO-START: zeros (5,), zeros (2,4), ones (5,), ones (2,4), full((2,3), 0.5) 를 만드세요
z1 = np.zeros(5)
z2 = np.zeros((2, 4))
o1 = np.ones(5)
o2 = np.ones((2, 4))
f1 = np.full((2, 3), 0.5)
# TODO-END
print(z1, z1.shape)
print(z2, z2.shape)
print(o1, o1.shape)
print(o2, o2.shape)
print(f1)

# %%
assert z2.sum() == 0 and o2.sum() == 8 and z2.shape == (2, 4)
assert (f1 == 0.5).all() and f1.shape == (2, 3)

# %% [markdown]
# ## Step 4. zeros_like / ones_like 와 기타 함수
#
# 기존 배열과 같은 shape·dtype 의 배열을 만듭니다. `np.empty`, `np.eye` 도 간단히 써 봅니다.

# %%
base = np.array([[1, 2], [3, 4]])
print(base.shape)
# TODO-START: base 와 같은 형태의 zeros_like 와 ones_like 배열 zl, ol 을 만드세요
zl = np.zeros_like(base)
ol = np.ones_like(base)
# TODO-END
print(zl, zl.shape)
print(ol, ol.shape)
print(np.eye(3))
print(np.empty((2, 2)).shape)  # 값은 초기화되지 않은 임의 값
assert zl.shape == ol.shape == base.shape and zl.dtype == base.dtype

# %% [markdown]
# ## 정리 / 생각해 보기
# 1. `np.arange(0, 1, 0.1)` 과 `np.linspace(0, 1, 10)` 은 같은 결과일까요? 원소 개수를 세어 보세요.
# 2. 정확히 N개의 점이 필요할 때는 어느 함수가 더 안전할까요?

# %% [markdown]
# # B01-L01 · 배열 생성과 속성 확인
#
# **목표**: `np.array()` 로 1·2·3차원 배열을 만들고 `shape`, `ndim`, `size`, `dtype`, `itemsize` 속성을 읽는다.
#
# **소요 시간**: 15분

# %%
import numpy as np
from labenv import SMOKE

print("NumPy", np.__version__)

# %% [markdown]
# ## Step 1. 1차원·2차원·3차원 배열 만들기
#
# 중첩된 리스트의 괄호 깊이가 곧 차원 수입니다. 아래 세 배열을 직접 만들어 보세요.
# - `arr1`: `[1, 2, 3, 4]`
# - `arr2`: 2행 3열 (`1~6`)
# - `arr3`: `1~24` 를 담은 (3, 2, 4) 형태

# %%
# TODO-START: np.array([1, 2, 3, 4]) 형태로 arr1 을 만드세요
arr1 = np.array([1, 2, 3, 4])
# TODO-END

# TODO-START: 리스트 안에 리스트를 넣어 2행 3열 arr2 를 만드세요
arr2 = np.array([[1, 2, 3], [4, 5, 6]])
# TODO-END

# TODO-START: 3중 리스트로 (3, 2, 4) 형태 arr3 를 만드세요 (1~24)
arr3 = np.array([[[1, 2, 3, 4], [5, 6, 7, 8]],
                 [[9, 10, 11, 12], [13, 14, 15, 16]],
                 [[17, 18, 19, 20], [21, 22, 23, 24]]])
# TODO-END

# %%
for a in (arr1, arr2, arr3):
    print(a)
    print(type(a))
    print()

# %%
assert isinstance(arr3, np.ndarray)
assert arr1.shape == (4,) and arr2.shape == (2, 3) and arr3.shape == (3, 2, 4)
print("Step 1 OK")

# %% [markdown]
# ## Step 2. 속성 출력 함수 만들기
#
# 속성을 반복해서 확인할 것이므로 `print_att(arr)` 함수로 묶습니다.
# 5개 속성(`shape`, `ndim`, `size`, `dtype`, `itemsize`)을 모두 출력하세요.

# %%
def print_att(arr):
    # TODO-START: 5개 속성을 print 하세요 (예: print("shape :", arr.shape))
    print("shape    :", arr.shape)
    print("ndim     :", arr.ndim)
    print("size     :", arr.size)
    print("dtype    :", arr.dtype)
    print("itemsize :", arr.itemsize)
    # TODO-END


# %% [markdown]
# ## Step 3. 세 배열의 속성 비교
#
# 1·2·3차원 배열에 `print_att` 를 적용하고, 어떤 속성이 어떻게 달라지는지 관찰합니다.

# %%
for a in (arr1, arr2, arr3):
    print_att(a)
    print("-" * 20)

# %% [markdown]
# ## Step 4. 속성 사이의 관계 검증
#
# - `ndim == len(shape)`
# - `size` 는 `shape` 각 원소의 곱
# - 전체 메모리 `nbytes` 는 `size * itemsize`
#
# 세 관계를 `assert` 로 확인하는 코드를 작성하세요.

# %%
for a in (arr1, arr2, arr3):
    # TODO-START: ndim, size, nbytes 관계를 assert 로 검증하세요
    assert a.ndim == len(a.shape)
    assert a.size == int(np.prod(a.shape))
    assert a.nbytes == a.size * a.itemsize
    # TODO-END
print("속성 관계 검증 OK")
print("arr3 전체 메모리(bytes):", arr3.nbytes)

# %% [markdown]
# ## 정리 / 생각해 보기
# 1. 교재 결과에는 `dtype : int32`, `itemsize : 4` 로 나오지만 이 환경에서는 어떻게 나왔나요? 왜 환경마다 다를까요?
# 2. `shape` 가 `(3, 2, 4)` 일 때 `axis 0` 의 길이는 얼마인가요?

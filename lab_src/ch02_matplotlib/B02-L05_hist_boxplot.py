# %% [markdown]
# # B02-L05 · 히스토그램과 박스플롯
#
# **목표**: 연속형 데이터의 분포를 `hist()` 와 `boxplot()` 으로 확인하고 구간 수(bins)와 색상, 이상치 표시를 조절한다.
#
# **소요시간**: 15분

# %%
import numpy as np
import matplotlib.pyplot as plt

plt.style.use("default")
np.random.seed(0)

# %% [markdown]
# ## Step 1. 기본 히스토그램 (Practice 9-1)
#
# 평균 172, 표준편차 10 인 정규분포(키 데이터) 250개를 구간으로 나눠 개수를 센다. `bins` 를 주지 않으면 10개 구간이다.
# (교재 목표 문구의 "막대 그래프"는 "히스토그램"의 오기이다.)

# %%
x = np.random.normal(172, 10, 250)
# TODO-START: plt.hist(x) 를 호출하고 반환값 counts, edges, patches 를 받기
counts, edges, patches = plt.hist(x)
# TODO-END
assert len(counts) == 10 and counts.sum() == 250
print("구간 경계:", edges.round(1))
plt.show()
plt.close("all")

# %% [markdown]
# ## Step 2. bins 와 색상 (Practice 9-2)

# %%
# TODO-START: bins=20, color='#05ae1c' 로 히스토그램 그리기
counts20, edges20, _ = plt.hist(x, bins=20, color="#05ae1c")
# TODO-END
assert len(counts20) == 20 and counts20.sum() == 250
plt.show()
plt.close("all")

# %% [markdown]
# `bins` 를 너무 작게/크게 하면 분포 모양이 어떻게 달라지는지 비교해 보자.

# %%
fig, ax = plt.subplots(1, 3, figsize=(12, 3.5), sharey=True)
for a, b in zip(ax, [3, 10, 60]):
    a.hist(x, bins=b, color="#05ae1c")
    a.set_title(f"bins={b}")
plt.show()
plt.close("all")

# %% [markdown]
# ## Step 3. 박스플롯 (Practice 10-1)
#
# 박스는 1사분위수(Q1)~3사분위수(Q3), 박스 안의 선은 중앙값, 수염(whisker) 밖의 점은 이상치(outlier)이다.

# %%
x = np.random.normal(10, 3, 100)
y = np.random.normal(13, 3, 100)
z = np.random.normal(8, 5, 100)
# TODO-START: plt.boxplot([x, y, z]) 를 그리고 plt.xticks([1,2,3], ['A','B','C']) 로 눈금 이름 지정
plt.boxplot([x, y, z])
plt.xticks([1, 2, 3], ["A", "B", "C"])
# TODO-END
assert len(plt.gca().lines) > 0
assert [t.get_text() for t in plt.gca().get_xticklabels()] == ["A", "B", "C"]
plt.show()
plt.close("all")

# %% [markdown]
# ## Step 4. 박스 채우기와 이상치 마커 (Practice 10-2)

# %%
# TODO-START: boxplot 에 patch_artist=True, sym='ro' 를 지정하고 xticks 를 A, B, C 로 설정
bp = plt.boxplot([x, y, z], patch_artist=True, sym="ro")
plt.xticks([1, 2, 3], ["A", "B", "C"])
# TODO-END
assert len(bp["boxes"]) == 3
assert len(plt.gca().patches) == 3
plt.show()
plt.close("all")

# %% [markdown]
# 박스플롯 숫자와 실제 통계를 비교해 보자.

# %%
for name, d in zip("ABC", [x, y, z]):
    q1, med, q3 = np.percentile(d, [25, 50, 75])
    print(f"{name}: Q1={q1:.2f} 중앙값={med:.2f} Q3={q3:.2f} IQR={q3 - q1:.2f}")

# %% [markdown]
# ## 정리 / 생각해 보기
#
# 1. 막대 그래프와 히스토그램의 x 축 데이터 종류는 어떻게 다른가?
# 2. C 그룹의 박스가 더 긴 이유는 무엇인가(힌트: 표준편차)?
# 3. 이상치는 어떤 기준(IQR 의 몇 배)으로 표시될까?

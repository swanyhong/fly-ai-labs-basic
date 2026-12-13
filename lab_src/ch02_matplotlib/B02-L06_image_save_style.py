# %% [markdown]
# # B02-L06 · 이미지 표시·저장과 스타일시트
#
# **목표**: `imshow()` 로 이미지를 표시하고 `savefig()` 로 그래프를 파일로 저장하며, 스타일시트와 `rcParams` 로 전체 스타일을 바꾼다.
#
# **소요시간**: 15분

# %%
from pathlib import Path

import numpy as np
import matplotlib.image as img
import matplotlib.pyplot as plt
from sklearn.datasets import load_sample_image

plt.style.use("default")
OUT = Path("output")
OUT.mkdir(exist_ok=True)

# %% [markdown]
# ## Step 1. 이미지 파일 읽고 표시 (Practice 11-1)
#
# 교재의 `myimg.png` 대신 scikit-learn 에 포함된 샘플 이미지(`china.jpg`)를 PNG 로 저장해 사용한다.
# 이미지는 `(높이, 너비, 채널)` 형태의 배열이다.

# %%
china = load_sample_image("china.jpg")
plt.imsave(OUT / "myimg.png", china)
print(china.shape, china.dtype)

# %%
# TODO-START: img.imread() 로 output/myimg.png 를 읽어 image 에 저장하고 plt.imshow(image) 로 표시
image = img.imread(OUT / "myimg.png")
plt.imshow(image)
# TODO-END
plt.xticks([])
plt.yticks([])
assert image.shape[:2] == (427, 640)  # imsave 는 RGBA(4채널) PNG 로 저장한다
print("imread 결과:", image.dtype, image.min(), image.max())
plt.show()
plt.close("all")

# %% [markdown]
# `imread` 는 PNG 를 `float32`(0~1) 로 읽고, 이 PNG 는 투명도(A) 채널을 포함한 4채널이다. 배열이므로 슬라이싱으로 일부분을 잘라 표시할 수 있다.

# %%
# TODO-START: 이미지의 위쪽 절반(image[:h//2]) 만 잘라 crop 에 저장하고 imshow
h = image.shape[0]
crop = image[: h // 2]
plt.imshow(crop)
# TODO-END
assert crop.shape[:2] == (213, 640)
plt.show()
plt.close("all")

# %% [markdown]
# ## Step 2. 그래프를 파일로 저장 (Practice 11-2)
#
# `savefig()` 는 `plt.show()` **이전**에 호출해야 한다. show 이후에는 Figure 가 비워질 수 있다.

# %%
x = np.arange(1, 30)
y = np.log(x)
plt.plot(x, y)
fig = plt.gcf()
fig.set_size_inches(8, 6)
# TODO-START: plt.savefig(OUT / 'fig1.png') 로 저장
plt.savefig(OUT / "fig1.png")
# TODO-END
assert (OUT / "fig1.png").exists()
saved = img.imread(OUT / "fig1.png")
print("저장된 이미지 shape:", saved.shape)  # dpi 100 x (8x6 인치) => 600x800 픽셀
assert saved.shape[:2] == (600, 800)
plt.show()
plt.close("all")

# %% [markdown]
# ## Step 3. 스타일시트 (Practice 12-1)
#
# **교재 정정**: 스타일 적용 함수는 `plt.use()` 가 아니라 `plt.style.use()` 이다.

# %%
print(len(plt.style.available), "개 스타일 사용 가능")
fig, ax = plt.subplots(1, 4, figsize=(16, 3.5))
for a, s in zip(ax, ["ggplot", "classic", "Solarize_Light2", "default"]):
    with plt.style.context(s):
        # 컨텍스트 안에서 만든 Axes 는 해당 스타일이 적용된다
        f2, a2 = plt.subplots(figsize=(4, 3.5))
        a2.plot(x, y)
        a2.set_title(s)
        f2.savefig(OUT / f"style_{s}.png")
        plt.close(f2)
    a.imshow(img.imread(OUT / f"style_{s}.png"))
    a.axis("off")
plt.show()
plt.close("all")

# %%
# TODO-START: plt.style.use('ggplot') 을 적용하고 plt.plot(x, y) 그리기
plt.style.use("ggplot")
plt.plot(x, y)
# TODO-END
assert plt.gca().get_facecolor()[:3] != (1.0, 1.0, 1.0)
plt.show()
plt.close("all")

# %% [markdown]
# ## Step 4. rcParams 로 개별 값 설정 (Practice 12-2)

# %%
plt.style.use("default")
# TODO-START: figure.figsize=(6,3), lines.linewidth=3, lines.linestyle='-.' 를 plt.rcParams 에 설정
plt.rcParams["figure.figsize"] = (6, 3)
plt.rcParams["lines.linewidth"] = 3
plt.rcParams["lines.linestyle"] = "-."
# TODO-END
plt.plot(x, y)
assert plt.gca().lines[0].get_linewidth() == 3
assert plt.gca().lines[0].get_linestyle() == "-."
plt.show()
plt.close("all")

# %%
# 이후 실습에 영향을 주지 않도록 기본값으로 복원
plt.rcdefaults()
plt.style.use("default")
assert plt.rcParams["lines.linewidth"] == 1.5

# %% [markdown]
# ## 정리 / 생각해 보기
#
# 1. `plt.style.use()` 와 `plt.rcParams[...]` 는 각각 어떤 범위의 설정을 바꾸는가?
# 2. `savefig()` 를 `show()` 뒤에 호출하면 빈 이미지가 저장될 수 있는 이유는?
# 3. 보고서용 그림을 저장할 때 `dpi` 와 `bbox_inches='tight'` 를 어떻게 활용할까?

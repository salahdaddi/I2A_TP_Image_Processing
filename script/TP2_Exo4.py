import cv2
import numpy as np
import matplotlib.pyplot as plt


img1 = cv2.imread("Images/TAI_globules_rouges.jpg", cv2.IMREAD_GRAYSCALE)


seuil, img_bin = cv2.threshold(
    img1, 0, 255,
    cv2.THRESH_BINARY + cv2.THRESH_OTSU
)

bord = np.concatenate([
    img1[0, :], img1[-1, :],
    img1[:, 0], img1[:, -1]
])

if np.median(bord) > seuil:
    img_bin = cv2.bitwise_not(img_bin)

img1 = img_bin.copy()


plt.figure(figsize=(12, 5))

plt.subplot(1, 2, 1)
plt.imshow(cv2.imread("Images/TAI_globules_rouges.jpg"),
           cmap="gray")
plt.title("Image originale")
plt.axis("off")

plt.subplot(1, 2, 2)
plt.imshow(img1, cmap="gray")
plt.title("Image binarisée")
plt.axis("off")

plt.show()
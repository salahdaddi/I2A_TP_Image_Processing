import cv2
import numpy as np
import matplotlib.pyplot as plt

# appliquer sur l'image im1 le bruit blanc Gaussien d'une variance = 100
im1 = cv2.imread('Images\cameraman.bmp',cv2.IMREAD_GRAYSCALE)
bruit = np.random.normal(0, 10, im1.shape)
im2 = im1.astype(np.float32) + bruit
im2 = np.clip(im2, 0, 255)

# appliquer sur l'image im1 un bruit a effet de poivre et de sel
# Sel : pixel blanc, intensité 255.
# Poivre : pixel noir, intensité 0.
def sp_noise(image, prob):
    output = image.copy()

    # Parcourir les pixels
    for i in range(image.shape[0]):
        for j in range(image.shape[1]):

            r = np.random.random()

            if r < prob / 2:
                output[i, j] = 0

            elif r < prob:
                output[i, j] = 255

    return output
im3 = sp_noise(im1, 0.1)

plt.figure(figsize=(10, 4))
plt.subplot(1, 3, 1)
plt.imshow(im1, cmap="gray")
plt.title("Image originale")

plt.subplot(1, 3, 2)
plt.imshow(im2, cmap="gray")
plt.title("Bruit gaussien")

plt.subplot(1, 3, 3)
plt.imshow(im3, cmap="gray")
plt.title("Bruit sel et poivre")
plt.show()

# Enregistrer l'image bruitée
cv2.imwrite(
    "Images/cameraman_bruit_sel_poivre_p_10.bmp",
    im3
)

cv2.imwrite(
    "Images/cameraman_bruit_gauss_sig0_001.bmp",
    im2
)
# Conclusion
'''
- Le bruit gaussien introduit des variations aléatoires d’intensité sur les pixels de l’image.
  Son effet augmente avec la variance.
- Le bruit sel et poivre remplace aléatoirement certains pixels par des valeurs extrêmes
  0 ou 255. Son effet augmente avec la probabilité de modification. 
Les deux types de bruit dégradent l’image, mais leur apparence est différente.

'''
import numpy as np
import cv2
import matplotlib.pyplot as plt

im1 = cv2.imread("Images/cameraman.bmp", cv2.IMREAD_GRAYSCALE)

im2 = cv2.imread("Images/cameraman_bruit_gauss_sig0_001.bmp", cv2.IMREAD_GRAYSCALE)

im3 = cv2.imread("Images/cameraman_bruit_sel_poivre_p_10.bmp", cv2.IMREAD_GRAYSCALE)

# Vérification du chargement
if im1 is None or im2 is None or im3 is None:
    raise FileNotFoundError("Une ou plusieurs images sont introuvables.")

# Vérification des dimensions
if im1.shape != im2.shape or im1.shape != im3.shape:
    raise ValueError("Les trois images doivent avoir les mêmes dimensions.")

# Affichage des images
plt.figure(figsize=(12, 4))

plt.subplot(1, 3, 1)
plt.imshow(im1, cmap="gray")
plt.title("Image originale im1")
plt.axis("off")

plt.subplot(1, 3, 2)
plt.imshow(im2, cmap="gray")
plt.title("Image bruitée im2")
plt.axis("off")

plt.subplot(1, 3, 3)
plt.imshow(im3, cmap="gray")
plt.title("Image bruitée im3")
plt.axis("off")

plt.tight_layout()
plt.show()

def filtreNagao(im, taille):

    # Vérification de la taille de la fenêtre
    if taille < 3 or taille % 2 == 0:
        raise ValueError("La taille doit être impaire et supérieure ou égale à 3.")

    # Conversion en float pour les calculs
    im = im.astype(np.float64)

    hauteur, largeur = im.shape

    # Taille des sous-régions
    s = (taille + 1) // 2

    # Positions des neuf sous-régions
    positions = [
        (0, 0), (0, (taille-s)//2), (0, taille-s),
        ((taille-s)//2, 0),
        ((taille-s)//2, (taille-s)//2),
        ((taille-s)//2, taille-s),
        (taille-s, 0),
        (taille-s, (taille-s)//2),
        (taille-s, taille-s)
    ]

    # Padding de l'image
    p = taille // 2

    image_pad = np.pad(
        im,
        ((p, p), (p, p)),
        mode="reflect"
    )

    # Image résultat
    resultat = np.zeros((hauteur, largeur), dtype=np.float64)

    # Parcours des pixels
    for i in range(hauteur):
        for j in range(largeur):

            # Extraction de la fenêtre locale
            fenetre = image_pad[
                i:i+taille,
                j:j+taille
            ]

            meilleure_variance = float("inf")
            meilleure_moyenne = 0

            # Analyse des neuf sous-régions
            for x, y in positions:

                region = fenetre[
                    x:x+s,
                    y:y+s
                ]

                # Calcul de la moyenne
                moyenne = np.mean(region)

                # Calcul de la variance
                variance = np.var(region)

                # Recherche de la variance minimale
                if variance < meilleure_variance:

                    meilleure_variance = variance
                    meilleure_moyenne = moyenne

            # Remplacement du pixel central
            resultat[i, j] = meilleure_moyenne

    # Conversion en uint8
    return np.clip(resultat, 0, 255).astype(np.uint8)


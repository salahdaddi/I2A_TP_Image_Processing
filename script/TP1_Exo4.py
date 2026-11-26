
import cv2

# 1) Lire l'image im1
im1 = cv2.imread("Images/pepper.bmp")

# Vérifier que l'image est bien chargée
if im1 is None:
    print("Erreur : impossible de lire l'image.")
    exit()

# 2) Lire la taille de l'image dans h et w
h, w = im1.shape[:2]
print("Hauteur :", h)
print("Largeur :", w)

# 3) Redimensionner l'image en divisant sa taille par 2
im2 = cv2.resize(im1, (w // 2, h // 2))

# 4) Cropper une région de l'image
im3 = im1[30:150, 200:400]

# 5) Copier im1 dans im4 et dessiner un rectangle bleu
im4 = im1.copy()

cv2.rectangle(
    im4,
    (200, 30),   # Coin supérieur gauche (x, y)
    (400, 150),  # Coin inférieur droit (x, y)
    (255, 0, 0), # Bleu en BGR
    2            # Épaisseur du contour
)

# Ajouter le texte en vert à la position (200, 20)
cv2.putText(
    im4,
    "Mon rectangle",
    (200, 20),
    cv2.FONT_HERSHEY_SIMPLEX,
    0.7,
    (0, 255, 0),  # Vert en BGR
    2
)

# 6) Appliquer une rotation de 90 degrés
im5 = cv2.rotate(im1, cv2.ROTATE_90_CLOCKWISE)

# 7) Appliquer un flou gaussien
im6 = cv2.GaussianBlur(im1, (5, 5), 0)

# 8) Afficher toutes les images créées
cv2.imshow("im1 - Image originale", im1)
cv2.imshow("im2 - Image redimensionnee", im2)
cv2.imshow("im3 - Image croppee", im3)
cv2.imshow("im4 - Rectangle et texte", im4)
cv2.imshow("im5 - Image rotatee", im5)
cv2.imshow("im6 - Flou gaussien", im6)

cv2.waitKey(0)
cv2.destroyAllWindows()

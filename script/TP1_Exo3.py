import cv2
# code personnel
img = cv2.imread('Images/compteur.jpg')
height , weight, channels = img.shape
imgb2 = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
for h in range(0,height-1):
    for w in range(0,weight-1):
        if imgb2[h,w] > 80:
            imgb2[h,w]= 255
        else :
            imgb2[h,w] = 0
#  en utilisant les fonctions openCV
_, imgb1 = cv2.threshold(img, 80, 255, cv2.THRESH_BINARY)

cv2.imshow('imgb2',imgb2)
cv2.imshow('imgb1',imgb1)
cv2.waitKey(0)
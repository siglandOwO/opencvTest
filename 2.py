import cv2
import numpy as np
import matplotlib as mb

img1 = cv2.imread("image3.jpg")
if img1 is None:
    print("无法正确读取图像")
    exit(1)

print(img1.shape)
height, width = img1.shape[:2]

pixel = img1[100, 200]
print("像素100, 200的BGR值为:", pixel)
img1[100, 200] = [0, 0, 255] #红色

imgCrop = img1[100: 300, 0: 200]

imgResize1 = cv2.resize(img1, (400, 300))
scalex = 1.5
scaley = 0.5
imgResize2 = cv2.resize(img1, (int(scalex*width), int(scaley*height)))

imgFlipH = cv2.flip(img1, 1)
imgFlipW = cv2.flip(img1, 0)
imgFlipHW = cv2.flip(img1, -1)

b, g, r = cv2.split(img1)
imgRGB = cv2.merge([r, g, b]) #转为RGB通道

imgHomework = cv2.flip(cv2.resize(img1[100: 300, 500: 700], (300, 300)), 0)

cv2.imshow("origin", img1)
cv2.imshow("cropped", imgCrop)
cv2.imshow("resized1", imgResize1)
cv2.imshow("resized2", imgResize2)
cv2.imshow("flipH", imgFlipH)
cv2.imshow("flipW", imgFlipW)
cv2.imshow("flipHW", imgFlipHW)

cv2.imshow("homeWork", imgHomework)
cv2.imwrite("homework2.jpg", imgHomework)

cv2.waitKey(0)
cv2.destroyAllWindows()
import cv2
import numpy as np

img1 = cv2.imread("image3.jpg")
img2 = cv2.imread("font.png")

if  img1 is None or img2 is None:
    print("读取失败，检查路径")
    exit(1)
img2 = cv2.resize(img2, (img1.shape[1], img1.shape[0]))

imgAdd = cv2.add(img1, img2)
imgAddNp = img1 + img2
imgx = img1*img2

imgBlended = cv2.addWeighted(img1, 0.75, img2, 0.25, 0)

watermark = np.zeros_like(img1, dtype=np.uint8)
cv2.putText(watermark, "邦邦邦邦邦邦邦邦", (img1.shape[1]-400, img1.shape[0]-100), 
            cv2.FONT_HERSHEY_SIMPLEX, 2, (255,255,255), 3)

imgWatermark = cv2.bitwise_or(img1, watermark)


cv2.imshow("imgAdd", imgAdd)
cv2.imshow("imgAddNp", imgAddNp)
cv2.imshow("imgx", imgx)
cv2.imshow("imgBlended", imgBlended)
cv2.imshow("imgWaterMark", imgWatermark)

cv2.waitKey(0)
cv2.destroyAllWindows()
import cv2

imgg = cv2.imread("image2.png")
imgg = cv2.cvtColor(imgg, cv2.COLOR_BGR2GRAY)

ret, imgBin = cv2.threshold(imgg, 127, 255, cv2.THRESH_BINARY)

imgApdative = cv2.adaptiveThreshold(imgg,
                                    255, 
                                    cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
                                    cv2.THRESH_BINARY,
                                    11,
                                    2)
kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (5, 5))

# 腐蚀
imgErode = cv2.erode(imgApdative, kernel, iterations=1)
# 膨胀
imgDilate = cv2.dilate(imgApdative, kernel, iterations=1)

imgOpen = cv2.morphologyEx(imgApdative, cv2.MORPH_OPEN, kernel)
imgClose = cv2.morphologyEx(imgApdative, cv2.MORPH_CLOSE, kernel)

cv2.imshow("Bin", imgBin)
cv2.imshow("Adaptive", imgApdative)

cv2.imshow("Open", imgOpen)
cv2.imshow("Close", imgClose)

cv2.imwrite("homework5.png", imgApdative)
print("保存成功")
cv2.waitKey(0)
cv2.destroyAllWindows()

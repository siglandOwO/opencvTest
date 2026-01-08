import cv2

grayImg = cv2.imread("image2.png", cv2.IMREAD_GRAYSCALE)
if grayImg is None:
    print("图片读取错误，请检查路径是否正确")
    exit(1)
cv2.imshow("grayImg", grayImg)

key = cv2.waitKey(0)
print(key)

if key == ord("s"):
    cv2.imwrite("gray_img.png", grayImg)
    print("图像已保存")
    cv2.destroyAllWindows()
else:
    print("图像未保存")
    cv2.destroyAllWindows()

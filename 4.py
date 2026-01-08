import cv2
import numpy as np

def addSaltPepperNoise(image, salt_prob:float, pepper_prob:float):
    noisy_image = image.copy()
    
    h, w = image.shape[0], image.shape[1]
    
    random_values = np.random.rand(h, w)
    
    salt_mask = random_values < salt_prob

    pepper_mask = (random_values >= salt_prob) & (random_values < salt_prob + pepper_prob)
    
    if len(image.shape) == 2:
        #灰度
        noisy_image[salt_mask] = 255
        noisy_image[pepper_mask] = 0
    else:
        #彩色
        noisy_image[salt_mask, :] = 255
        noisy_image[pepper_mask, :] = 0
    
    return noisy_image

img = cv2.imread("image3.jpg")

imgNoised = addSaltPepperNoise(img, 0.05, 0.05)

imgBlur = cv2.blur(imgNoised, (2, 2))
imgGaos = cv2.GaussianBlur(imgNoised, (45, 45), 1.5)
imgMid = cv2.medianBlur(imgNoised, 81)
imgBilateral = cv2.bilateralFilter(imgNoised, 9, 75, 75)

cv2.imshow("noised", imgNoised)
cv2.imshow("blur", imgBlur)
cv2.imshow("GaosBlur", imgGaos)
cv2.imshow("MidBlur", imgMid)
cv2.imshow("BilateralBlur", imgBilateral)

cv2.waitKey(0)
cv2.destroyAllWindows()

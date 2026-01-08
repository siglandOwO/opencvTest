import cv2
import numpy as np

img1 = cv2.imread("dxpass_sigland.png")
img2 = cv2.imread("maimai_buddies+.png")
# arr = np.random.randint(0, 256, (100, 100, 3)).astype(np.uint8)

# print(im)
print(img1.shape)
print(img2.shape)
# im[100:200, 200:300] = arr
img3 = cv2.addWeighted(img1, 0.5, img2, 0.5, 1)

# im_new = cv2.resize(img1, dsize=None, fx=1.5, fy=0.5)
# print(im_new.shape)
# cv2.imshow("addWeighted.png", img3)
# cv2.waitKey(0)
# cv2.destroyAllWindows()

def addPeperSaltNoise(img, salt_prob=0.05, pepper_prob=0.05):
    """
    添加椒盐噪声
    :param img: 输入图像
    :param salt_prob: 盐噪声概率
    :param pepper_prob: 椒噪声概率
    :return: 加入噪声后的图像
    """
    noisy_img = np.copy(img)
    total_pixels = img.size

    # 添加盐噪声
    num_salt = int(total_pixels * salt_prob)
    salt_coords = [np.random.randint(0, i - 1, num_salt) for i in img.shape]
    noisy_img[salt_coords[0], salt_coords[1], :] = 255

    # 添加椒噪声
    num_pepper = int(total_pixels * pepper_prob)
    pepper_coords = [np.random.randint(0, i - 1, num_pepper) for i in img.shape]
    noisy_img[pepper_coords[0], pepper_coords[1], :] = 0

    return noisy_img

cv2.imshow("addPeperSaltNoise.png", addPeperSaltNoise(img1))
cv2.waitKey(0)
cv2.destroyAllWindows()

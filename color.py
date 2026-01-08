import cv2
import numpy as np
import time

COLOR_RANGES = {
    'red_lower1': (0, 100, 100),
    'red_upper1': (10, 255, 255),
    'red_lower2': (160, 100, 100),
    'red_upper2': (180, 255, 255),

    'orange_lower': (10, 100, 100),
    'orange_upper': (20, 255, 255),

    'yellow_lower': (20, 100, 100),
    'yellow_upper': (30, 255, 255),

    'green_lower': (30, 100, 100),
    'green_upper': (80, 255, 255),

    'blue_lower': (80, 100, 100),
    'blue_upper': (120, 255, 255),

    'purple_lower': (120, 100, 100),
    'purple_upper': (150, 255, 255),

    'pink_lower': (150, 100, 100),
    'pink_upper': (180, 255, 255),

    'white_lower': (0, 0, 200),
    'white_upper': (180, 30, 255),

    'black_lower': (0, 0, 0),
    'black_upper': (180, 255, 30)
}

# img = cv2.imread("img/dxpass_sigland.png")
# print("图片数据模型：", img)

# # img若过大则缩小到合适大小
# while True:
#     if img.shape[0] > 800 or img.shape[1] > 800:
#         img = cv2.resize(img, dsize=None, fx=0.5, fy=0.5)
#     else:
#         break

# if img is None:
#     print("图片读取失败")
#     exit()
# hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)

# # 生成掩码(黄色)
# mask = cv2.inRange(hsv, COLOR_RANGES['yellow_lower'], COLOR_RANGES['yellow_upper'])
# # 对原始图像进行掩码操作
# result = cv2.bitwise_and(img, img, mask=mask)

# # 分离HSV通道
# h, s, v = cv2.split(hsv)

# # 显示HSV通道
# # cv2.imshow("Hue", h)
# # cv2.imshow("Saturation", s)
# # cv2.imshow("Value", v)

# # 显示结果
# cv2.imshow("Original", img)
# cv2.imshow("Mask", mask)
# cv2.imshow("Yellow Objects", result)



# cv2.waitKey(0)
# cv2.destroyAllWindows()




# # 方式1：调用摄像头（参数 0 表示默认摄像头）
# cap = cv2.VideoCapture(0)
# # 方式2：读取本地视频# 
# # cap = cv2.VideoCapture("Files/test_video.mp4")
# # 检查摄像头/视频是否打开
# if not cap.isOpened():    
#     raise Exception("无法打开摄像头/视频！")
# # 获取视频参数
# fps = int(cap.get(cv2.CAP_PROP_FPS))
# width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
# height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
# print(f"视频分辨率：{width}×{height}，帧率：{fps}")
# # 初始化视频写入器（保存处理后的视频）
# fourcc = cv2.VideoWriter_fourcc(*'XVID')
# out = cv2.VideoWriter("output/output_video_"+
#     str(time.localtime().tm_year)+
#     (str(time.localtime().tm_mon) if time.localtime().tm_mon > 9 else "0" + str(time.localtime().tm_mon)) +
#     (str(time.localtime().tm_mday) if time.localtime().tm_mday > 9 else "0" + str(time.localtime().tm_mday)) + 
#     (str(time.localtime().tm_hour) if time.localtime().tm_hour > 9 else "0" + str(time.localtime().tm_hour)) +
#     (str(time.localtime().tm_min) if time.localtime().tm_min > 9 else "0" + str(time.localtime().tm_min)) +
#     (str(time.localtime().tm_sec) if time.localtime().tm_sec > 9 else "0" + str(time.localtime().tm_sec)) +
#     ".avi", fourcc, fps, (width, height))
# # 逐帧处理
# while True:    
#     ret, frame = cap.read()  
#     # ret: 是否读取成功，frame: 帧图像    
#     if not ret:        
#         break  
#     # 视频结束        
#     # 对每一帧进行处理（例：转为灰度 + 边缘检测）    
#     frame_gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)    
#     edges = cv2.Canny(frame_gray, 100, 200)    
#     # 转换为彩色（方便保存）    
#     edges_color = cv2.cvtColor(edges, cv2.COLOR_GRAY2BGR)        
#     # 显示    
#     cv2.imshow("Original Frame", frame)    
#     cv2.imshow("Edges Frame", edges_color)        
#     # 保存帧    
#     out.write(edges_color)
#     # 按 q 退出   
#     if cv2.waitKey(1) & 0xFF == ord('q'): 
#         break     


# # 释放资源
# cap.release()
# out.release()
# cv2.destroyAllWindows()




# #  1. 加载预训练的分类器
# #     人脸分类器
# face_cascade = cv2.CascadeClassifier(
#     cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
# )
# # 眼睛分类器
# eye_cascade = cv2.CascadeClassifier(
#     cv2.data.haarcascades + 'haarcascade_eye.xml'
# )

# # 2. 检查分类器是否加载成功
# if face_cascade.empty():
#     print("错误：未能加载人脸分类器！")
# if eye_cascade.empty():
#     print("错误：未能加载眼睛分类器！")
# # 3. 打开摄像头（默认摄像头索引为0）
# # 如果电脑有多个摄像头，可以尝试改为1, 2等
# cap = cv2.VideoCapture(0)

# if not cap.isOpened():
#     print("错误：无法打开摄像头！")

# print("摄像头已打开，开始检测人脸和眼睛...")
# print("提示：按 'q' 键退出程序")

# while True:
#     # 4. 读取每一帧
#     ret, frame = cap.read()
#     if not ret:
#         print("错误：无法读取帧！")
#         break
    
#     # 5. 转换为灰度图（检测器需要灰度图像）
#     gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    
#     # 6. 检测人脸
#     # scaleFactor: 每次图像缩小的比例
#     # minNeighbors: 每个候选矩形应该保留的邻居数量
#     # minSize: 人脸的最小尺寸
#     faces = face_cascade.detectMultiScale(
#         gray,
#         scaleFactor=1.1,
#         minNeighbors=5,
#         minSize=(30, 30),
#         flags=cv2.CASCADE_SCALE_IMAGE
#     )
    
#     # 7. 遍历每个检测到的人脸
#     for (x, y, w, h) in faces:
#         # 绘制人脸矩形框（蓝色，较粗）
#         cv2.rectangle(frame, (x, y), (x+w, y+h), (255, 0, 0), 2)
        
#         # 在人脸区域内检测眼睛（提高效率和准确性）
#         # ROI: Region of Interest (感兴趣区域)
#         face_roi_gray = gray[y:y+h, x:x+w]
#         face_roi_color = frame[y:y+h, x:x+w]
        
#         # 8. 在脸部ROI中检测眼睛
#         eyes = eye_cascade.detectMultiScale(
#             face_roi_gray,
#             scaleFactor=1.1,
#             minNeighbors=3,  # 眼睛检测可以降低此值
#             minSize=(20, 20)  # 眼睛最小尺寸
#         )
        
#         # 9. 绘制眼睛矩形框（绿色，较细）
#         for (ex, ey, ew, eh) in eyes:
#             # 注意：眼睛坐标是相对于人脸ROI的，需要加上人脸的偏移量
#             cv2.rectangle(face_roi_color, (ex, ey), 
#                         (ex+ew, ey+eh), (0, 255, 0), 1)
    
#     # 10. 显示结果
#     cv2.imshow('人脸和眼睛检测 - 按 q 退出', frame)
    
#     # 11. 按'q'键退出循环
#     # 注意：需要先点击OpenCV窗口，再按q键
#     if cv2.waitKey(10) & 0xFF == ord('q'):
#         print("用户退出程序")
#         break

# # 12. 释放资源并关闭窗口
# cap.release()
# cv2.destroyAllWindows()
# print("程序结束")


# # 读取图像
# img = cv2.imread('img/dxpass_sigland.png')
# gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# # 创建SIFT检测器
# sift = cv2.SIFT_create()

# # 检测关键点并计算描述符
# keypoints, descriptors = sift.detectAndCompute(gray, None)

# # 在图像上绘制关键点
# # flags参数可控制绘制细节，如 cv2.DRAW_MATCHES_FLAGS_DRAW_RICH_KEYPOINTS 会显示方向
# img_with_keypoints = cv2.drawKeypoints(
#     img, 
#     keypoints, 
#     None, 
#     flags=cv2.DRAW_MATCHES_FLAGS_DRAW_RICH_KEYPOINTS
# )

# print(f"SIFT检测到 {len(keypoints)} 个关键点")
# print(f"描述符维度: {descriptors.shape}")  # (关键点数, 128)

# cv2.imshow('SIFT Keypoints', img_with_keypoints)


# 读取两张图像（例如同一物体的不同视角）
img1 = cv2.imread('img/dxpass_sigland.png', 0)
img2 = cv2.imread('img/dxpass_sigland_ray.png', 0)

# 使用ORB检测特征
orb = cv2.ORB_create()
kp1, des1 = orb.detectAndCompute(img1, None)
kp2, des2 = orb.detectAndCompute(img2, None)

# 创建BFMatcher（暴力匹配器）
# 对于ORB等二进制描述符，使用汉明距离（cv2.NORM_HAMMING）
bf = cv2.BFMatcher(cv2.NORM_HAMMING, crossCheck=True)

# 进行匹配
matches = bf.match(des1, des2)

# 按距离排序（距离越小，匹配越好）
matches = sorted(matches, key=lambda x: x.distance)

# 绘制前20个最佳匹配
img_matches = cv2.drawMatches(
    img1, kp1, img2, kp2, 
    matches[:20], None, 
    flags=cv2.DrawMatchesFlags_NOT_DRAW_SINGLE_POINTS
)

print(f"找到 {len(matches)} 个匹配对")
cv2.imshow('Feature Matches', img_matches)
cv2.waitKey(0)
cv2.destroyAllWindows()


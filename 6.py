
import cv2

img = cv2.imread("image3.jpg")  

imgGray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

ret, imgBin = cv2.threshold(imgGray, 127, 255, cv2.THRESH_BINARY_INV)
edges = cv2.Canny(imgGray, 100, 200)

# RETR_EXTERNAL：最外层轮廓
contours, hierarchy = cv2.findContours(imgBin, cv2.RETR_EXTERNAL, 
                                       cv2.CHAIN_APPROX_SIMPLE)

imgContour = img.copy()
for cnt in contours:
    
    area = cv2.contourArea(cnt)
    
    perimeter = cv2.arcLength(cnt, closed=True)
    
    x, y, w, h = cv2.boundingRect(cnt)
    
    cv2.drawContours(imgContour, [cnt], -1, (0,255,0), 2)

    cv2.rectangle(imgContour, (x,y), (x+w,y+h), (255,0,0), 2)

    cv2.putText(imgContour, f"s:{int(area)}", (x,y-10), 
                cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0,0,255), 1)


cv2.imshow("Edges", edges)
cv2.imshow("Contours", imgContour)
cv2.waitKey(0)
cv2.destroyAllWindows()

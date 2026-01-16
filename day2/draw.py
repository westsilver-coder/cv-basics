import cv2
import matplotlib.pyplot as plt

img = cv2.imread("../images/test.jpg")

cv2.line(
    img,
    (50, 50),   # 시작점 (x1, y1)
    (300, 200),  # 끝점 (x2, y2)
    (255, 0, 0), # 색 (BGR)
    2           # 두께
)

cv2.rectangle(
    img,
    (100,100),    # 좌상단 (x_min, y_min)
    (300, 300),   # 우하단 (x_max, y_max)
    (0, 255, 0),  
    2
)

cx = (100 + 300) // 2
cy = (100 + 300) // 2

cv2.circle(img, (cx,cy), 5, (0, 0, 255), -1)
# 그릴 대상 이미지, 중심 좌표, 반지름(픽셀 단위), 색, 내부 채우기

boxes = [
    (50, 50, 150, 150), # 첫 번째 box
    (200, 100, 350, 300) # 두 번째 box
]
# bbox = (x_min, y_min, x_max, y_max)
# list 안에 두 개의 tuple이 들어 있는 구조 (tuple = rectangle)

for (x1, y1, x2, y2) in boxes:
    cv2.rectangle(img, (x1,y1), (x2,y2), (0, 255, 0), 2)
'''
for box in boxes:
    draw box
'''

img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

plt.imshow(img_rgb)
plt.axis("off")
plt.show()
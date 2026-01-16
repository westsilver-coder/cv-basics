import cv2
import matplotlib.pyplot as plt

img = cv2.imread("../images/test.jpg")

print(img.shape)

cv2.circle(img, (100, 200), 5, (0, 0, 255), -1) # 빨강
cv2.circle(img, (150, 200), 5, (255, 0, 0), -1) # 파랑
cv2.circle(img, (200, 200), 5, (0, 255, 0), -1) # 초록

img_cvt = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

plt.imshow(img_cvt)
plt.axis("off")
plt.show()

crop = img[50:800, 100:400]

img_crop = cv2.cvtColor(crop, cv2.COLOR_BGR2RGB)

plt.imshow(img_crop)
plt.axis("off")
plt.show()
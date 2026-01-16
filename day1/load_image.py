import cv2
import matplotlib.pyplot as plt

img = cv2.imread("images/test.jpg")

print(type(img))
print(img.shape)

img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

plt.imshow(img_rgb) # 이미지를 현재 figure / axes에 그림
plt.axis("off") # x축, y축 눈금 + 테두리 제거
plt.show() # 지금까지 그린 것들을 화면에 렌더링

print(img[100, 200]) # (row, col) = (y, x)

img[100, 200] = [0, 0, 255] # BGR 기준

img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
# OpenCV는 이미지를 BGR 순서로 저장
# matplotlib은 RGB 순서로 해석
plt.imshow(img_rgb)
plt.axis("off")
plt.show()

crop = img[100:300, 200:400]

crop_rgb = cv2.cvtColor(crop, cv2.COLOR_BGR2RGB)
plt.imshow(crop_rgb)
plt.axis("off")
plt.show() 
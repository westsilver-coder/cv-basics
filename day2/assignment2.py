import cv2
import matplotlib.pyplot as plt

img = cv2.imread("../images/test.jpg")

cv2.line(
    img,
    (100,30),
    (50, 300),
    (255, 255, 0),
    3
)

cv2.line(
    img,
    (50,200),
    (50, 100),
    (0, 255, 255),
    3
)

cv2.rectangle(
    img,
    (20, 20),
    (75, 75),
    (0, 0, 255),
    2
)

cv2.rectangle(
    img,
    (75, 75),
    (100, 100),
    (0, 0, 255),
    2
)

cx1 = (20 + 75) // 2
cy1 = (20 + 75) // 2

cx2 = (75 + 100) // 2
cy2 = (75 + 100) // 2

cv2.circle(img, (cx1,cy1), 5, (0, 0, 255), -1)
cv2.circle(img, (cx2,cy2), 5, (0, 0, 255), -1)

boxes = [
    (25, 25, 50, 50),
    (50, 50, 100, 100),
    (100, 100, 200, 200)
]

for (x1, y1, x2, y2) in boxes:
    cv2.rectangle(img, (x1,y1), (x2,y2), (255, 0, 255), 2)

for (x1, y1, x2, y2) in boxes:
    crop = img[y1:y2, x1:x2]
    cropped_img = cv2.cvtColor(crop, cv2.COLOR_BGR2RGB)
    plt.imshow(cropped_img)
    plt.axis("off")
    plt.show()

img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

plt.imshow(img_rgb)
plt.axis("off")
plt.show()
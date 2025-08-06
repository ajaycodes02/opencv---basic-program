import cv2

img = cv2.imread("london.webp")

gray_img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

cv2.imshow("original_img", img)

cv2.imshow("gray_img", gray_img)

cv2.imwrite("gray_img.png", gray_img)

print(img.shape)
print(img.size)
import cv2

img = cv2.imread("london.webp")

cv2.imshow("show_img", img)

cv2.imwrite("new-img.png", img)

# cv2.waitKey(5000)
# cv2.destroyAllWindows()
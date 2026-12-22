import cv2
import numpy as np

# 300 satır, 400 sütun, 3 kanal: hepsi 0, yani siyah
image = np.zeros((300, 400, 3), dtype=np.uint8)

# Bütün piksellere aynı üç sayıyı ver
image[:] = (0, 0, 255)

print(image.shape)
print(image[0, 0])

cv2.imshow("pixels", image)
cv2.waitKey(0)  # bir tuşa basılana kadar bekle
cv2.destroyAllWindows()

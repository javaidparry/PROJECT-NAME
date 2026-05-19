import cv2
import numpy as np
import matplotlib.pyplot as plt

img = cv2.imread("dg.jpg")

kernel = np.ones((3,3), np.float32) / 9
avg = cv2.filter2D(img, -1, kernel)

plt.figure(figsize=(5,5))
plt.subplot(1,2,1)
plt.title('original')
plt.imshow(img)
plt.axis('off')
plt.subplot(1,2,2)
plt.title('blur')
plt.imshow(avg)
plt.axis('off')
plt.show()


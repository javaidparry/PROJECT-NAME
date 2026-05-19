import cv2
import numpy as np
import matplotlib.pyplot as plt
img=cv2.imread('dg.jpg')
blur=cv2.GaussianBlur(img,(5,5),0)
plt.figure(figsize=(10,10))
plt.subplot(1,2,1)
plt.imshow(img)
plt.title('Original Image')
plt.xticks([])
plt.yticks([])
plt.subplot(1,2,2)
plt.imshow(blur)
plt.title('Blurred Image')
plt.xticks([])
plt.yticks([])
plt.show()       
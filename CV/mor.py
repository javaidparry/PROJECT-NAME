import cv2 
import numpy as np 
import matplotlib.pyplot as plt
image = cv2.imread("im.jpg") 
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
_, binary = cv2.threshold(gray, 120, 255, cv2.THRESH_BINARY) 
kernel = np.ones((5,5), np.uint8) 
erosion = cv2.erode(binary, kernel, iterations=1)
dilation = cv2.dilate(binary, kernel, iterations=1)
opening = cv2.morphologyEx(binary, cv2.MORPH_OPEN, kernel) 
closing = cv2.morphologyEx(binary, cv2.MORPH_CLOSE, kernel)
titles = ["Original", "Binary", "Erosion", "Dilation", "Opening", "Closing"] 
images = [image, binary, erosion, dilation, opening, closing] 
 
plt.figure(figsize=(12,8)) 
for i in range(len(images)): 
    plt.subplot(2,3,i+1) 
    if len(images[i].shape) == 2: 
        plt.imshow(images[i], cmap='gray') 
    else: 
        plt.imshow(cv2.cvtColor(images[i], cv2.COLOR_BGR2RGB)) 
    plt.title(titles[i]) 
    plt.axis("off") 
 
plt.show()

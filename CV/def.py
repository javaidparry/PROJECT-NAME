import cv2 
import numpy as np 
import matplotlib.pyplot as plt 
#Read and Preprocess the Image 
image = cv2.imread("metal_part.jpg") 
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY) 
blur = cv2.GaussianBlur(gray, (5,5), 0) 
 # Convert Image to Binary 
_, binary = cv2.threshold(blur, 120, 255, cv2.THRESH_BINARY_INV) 
#Disclaimer: The content is curated from online/offline resources and used for educational purpose only 
 
contours, _ = cv2.findContours(binary, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE) 
#Select Largest Contour (Metal Component) 
main_contour = max(contours, key=cv2.contourArea) 
# Compute Convex Hull 
hull = cv2.convexHull(main_contour) 
# Draw Contour and Convex Hull 
contour_image = image.copy() 
cv2.drawContours(contour_image, [main_contour], -1, (0,255,0), 2) 
cv2.drawContours(contour_image, [hull], -1, (255,0,0), 2)
plt.figure(figsize=(8,6)) 
plt.imshow(cv2.cvtColor(contour_image, cv2.COLOR_BGR2RGB)) 
plt.title("Contour (Green) and Convex Hull (Blue)") 
plt.axis("off") 
plt.show()
import cv2
import matplotlib.pyplot as plt 
# Read image and convert to grayscale 
image = cv2.imread('im.jpg') 
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY) # convert bgr inage to gray
# Apply Sobel edge detection 
sobel_x = cv2.Sobel(gray, cv2.CV_64F, 1, 0, ksize=3)  # Horizontal edges 
sobel_y = cv2.Sobel(gray, cv2.CV_64F, 0, 1, ksize=3)  # Vertical edges 
sobel_combined = cv2.addWeighted(sobel_x, 0.5, sobel_y, 0.5, 0) 
# Display results 
plt.subplot(1, 2, 1), plt.imshow(gray, cmap='gray'), plt.title('Original') 
plt.subplot(1, 2, 2), plt.imshow(sobel_combined, cmap='gray'), plt.title('Sobel Edges') 
plt.show() 
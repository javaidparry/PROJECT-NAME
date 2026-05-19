import cv2
import matplotlib.pyplot as plt
image = cv2.imread('im.jpg') 
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY) 
# Apply Gaussian blur and Canny edge detection 
blurred = cv2.GaussianBlur(gray, (5, 5), 0) 
edges = cv2.Canny(blurred, threshold1=50, threshold2=150)  # Adjust thresholds 
# Display results 
plt.subplot(1, 2, 1), plt.imshow(gray, cmap='gray'), plt.title('Original') 
plt.subplot(1, 2, 2), plt.imshow(edges, cmap='gray'), plt.title('Canny Edges') 
plt.show() 
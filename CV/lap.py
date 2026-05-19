import cv2 
import matplotlib.pyplot as plt 
# Read image and convert to grayscale 
image = cv2.imread('im.jpg') 
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY) 
# Apply Gaussian blur and Laplacian edge detection 
blurred = cv2.GaussianBlur(gray, (3, 3), 0) 
laplacian = cv2.Laplacian(blurred, cv2.CV_64F) 
laplacian_abs = cv2.convertScaleAbs(laplacian)  # Convert to 8-bit image 
# Display results 
plt.subplot(1, 2, 1), plt.imshow(gray, cmap='gray'), plt.title('Original') 
plt.subplot(1, 2, 2), plt.imshow(laplacian_abs, cmap='gray'), plt.title('Laplacian Edges') 
plt.show()
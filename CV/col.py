import cv2
import matplotlib.pyplot as plt  
# Read the image (OpenCV reads images in BGR format)
image = cv2.imread("im.jpg")
image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB) 
# Convert BGR to Grayscale
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
# Convert BGR to HSV
hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)
# Convert BGR to LAB
lab = cv2.cvtColor(image, cv2.COLOR_BGR2LAB)
# Display images
plt.subplot(2,2,1) 
plt.title("Original RGB") 
plt.imshow(image_rgb) 
plt.axis("off") 
plt.subplot(2,2,2) 
plt.title("Grayscale") 
plt.imshow(gray, cmap='gray') 
plt.axis("off") 
plt.subplot(2,2,3) 
plt.title("HSV") 
plt.imshow(hsv) 
plt.axis("off") 
plt.subplot(2,2,4) 
plt.title("LAB") 
plt.imshow(lab) 
plt.axis("off") 
plt.show()
import cv2
import numpy as np
import matplotlib.pyplot as plt
img=cv2.imread('dg.jpg')
rezie=cv2.resize(img,(100,100))
flip_h=cv2.flip(rezie,1)
flip_v=cv2.flip(rezie,0)
flip_both=cv2.flip(rezie,-1)
cv2.imshow('flip_h',flip_h)
cv2.imshow('flip_v',flip_v)
cv2.imshow('flip_both',flip_both)
cv2.imshow('original',img)
cv2.waitKey(0)
cv2.destroyAllWindows() 

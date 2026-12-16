#----------------- RGB BASED Thresholding for color extraction-------------------------------------- 

from pathlib import Path
import cv2 
import numpy as np 

IMAGE_PATH = str(Path(__file__).resolve().parents[2] / "assets" / "car.jpg")

img = cv2.imread(IMAGE_PATH) 

# cv2.inRange(src, lowerb, upperb)
#if all three channels(BGR) stastifies the condition between the lower and upper bound, then the pixel is set to 255, else it is set to 0. 

lower = (0, 100, 100)
upper = (100, 255, 255)

mask = cv2.inRange(img, lower, upper)
print("Mask is: ", mask )

# bitwise_and(img, img)	Original image values remain unchanged
# bitwise_and(img1, img2)	Bitwise AND between two different images
# bitwise_and(img1, img2, mask=mask)	AND operation followed by mask-based pixel selection

# print(cv2.bitwise_and (img, img))
result = cv2.bitwise_and(img, img, mask=mask)

cv2.imshow("Original Image", img)
cv2.imshow("Binary Mask", mask)
cv2.imshow("Color Extracted", result)

cv2.waitKey(0) 
cv2.destroyAllWindows() 


# Cons of RGB based thresholding: 
#     1. Sensitive to lighting conditions , it will not work well if the lighting changes in the image. 
#     2. HSV mainly solves one problem: the same object looks like a different color in BGR when the lighting changes.
# In BGR, all three numbers changed. A rule like "R must be above 150" finds the sunny half and misses the shaded half.


#----------------- HSV BASED Thresholding for color extraction--------------------------------------------------
#HSV conversion is applied to every individual pixel in the image.
# HSV represents a color using three properties:

# H (Hue): What color is it? Red, green, blue, etc.
# S (Saturation): How strong or faded is that color?
# V (Value): How bright is that color?

import cv2

img = cv2.imread(IMAGE_PATH) 
hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV) 

cv2.imshow ("Original Image", img) 
cv2.imshow ("HSV Image", hsv) 

cv2.waitKey(0) 
cv2.destroyAllWindows() 

#What the image says here ? 
# Image has seprated  from brightness information. so that it's easier to extract the objects based on color.  
# it's speaks about single color in image  

#---------------- LAB BASED Thresholding for color extraction------------------------------------------------------

# LAB speaks about a color how it visualizes for human vision:
# What are the color visualizes for human vision G-R and B-Y 
# LAB: How light is the color, and where does it lie between green/red and blue/yellow?


import cv2 

img = cv2.imread(IMAGE_PATH)
lab = cv2.cvtColor(img, cv2.COLOR_BGR2LAB)

# ===Modify one channel and merge back to RGB ===

# We separated all three channels (L, A, and B).
# The L channel shows how the image looks using only lightness (brightness), while the color values (A and B) remain untouched.
# This allows us to alter only the lighting without affecting the image's colors.
# When lightness increases, shadows become brighter (less dark); when lightness decreases, shadows become darker.

#modify the lightness of image increase lightness by 50 and decrease the lightness by 50  
print("Single pixel in Image of lsv", lab[0,0])

l, a, b = cv2.split(lab) 

brightness_image = cv2.add(l, 100)
darker_image = cv2.subtract(l, 50)

#merge the brightness image to the original image 
brighter_lab = cv2.merge([brightness_image, a, b])

# Convert back to BGR so OpenCV can display the final color images
bright_car = cv2.cvtColor(brighter_lab, cv2.COLOR_LAB2BGR)

cv2.namedWindow("brightness Image", cv2.WINDOW_NORMAL)
cv2.imshow('brightness Image', brightness_image)


cv2.namedWindow("Original Image", cv2.WINDOW_NORMAL)
cv2.namedWindow("LAB Image", cv2.WINDOW_NORMAL)

cv2.imshow("Original Image", img) 
cv2.imshow("LAB Image", lab) 
cv2.imshow("L - Lightness", l) 
cv2.imshow("A - Green to Red", a) 
cv2.imshow("B - Blue to Yellow", b)


cv2.waitKey(0) 
cv2.destroyAllWindows()


# ====================================================YCrCB====================================

import cv2 
img = cv2.imread(IMAGE_PATH) 

yrcb = cv2.cvtColor(img, cv2.COLOR_BGR2YCrCb)
y, cr, cb = cv2.split(yrcb)

#single channel seprate improve brighntess 
lightness = cv2.subtract(y, 100) 

brighter = cv2.merge([lightness, cr, cb]) 

cv2.namedWindow("YCrCb brighter",cv2.WINDOW_NORMAL)
cv2.imshow("YCrCb brighter", brighter) 

cv2.namedWindow("YCrCb Image",cv2.WINDOW_NORMAL)
cv2.imshow("YCrCb Image", yrcb) 

cv2.waitKey(0)
cv2.destroyAllWindows()
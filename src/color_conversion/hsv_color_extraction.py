from pathlib import Path

IMAGE_PATH = str(Path(__file__).resolve().parents[2] / "assets" / "car_sample.jpg")

# import cv2 
# import numpy as np 


# #----------------- RGB BASED Thresholding for color extraction-------------------------------------- 

# img = cv2.imread(IMAGE_PATH) 

# # cv2.inRange(src, lowerb, upperb)
# #if all three channels(BGR) stastifies the condition between the lower and upper bound, then the pixel is set to 255, else it is set to 0. 

# lower = (0, 100, 100)
# upper = (100, 255, 255)

# mask = cv2.inRange(img, lower, upper)
# # print("Mask is: ", mask )

# # bitwise_and(img, img)	Original image values remain unchanged
# # bitwise_and(img1, img2)	Bitwise AND between two different images
# # bitwise_and(img1, img2, mask=mask)	AND operation followed by mask-based pixel selection

# # print(cv2.bitwise_and (img, img))
# result = cv2.bitwise_and(img, img, mask=mask)

# cv2.imshow("Original Image", img)
# cv2.imshow("Binary Mask", mask)
# cv2.imshow("Color Extracted", result)

# cv2.waitKey(0) 
# cv2.destroyAllWindows() 


# # Cons of RGB based thresholding: 
# #     1. Sensitive to lighting conditions , it will not work well if the lighting changes in the image. 
# #     2. HSV mainly solves one problem: the same object looks like a different color in BGR when the lighting changes.
# # In BGR, all three numbers changed. A rule like "R must be above 150" finds the sunny half and misses the shaded half.


#----------------- HSV BASED Thresholding for color extraction-------------------------------------- 
#HSV conversion is applied to every individual pixel in the image.

import cv2

img = cv2.imread(IMAGE_PATH) 
hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV) 

cv2.imshow ("Original Image", img) 
cv2.imshow ("HSV Image", hsv) 

cv2.waitKey(0) 
cv2.destroyAllWindows() 

#What the image says here ? 
# Image has seprated from brightness information. so that it's easier to extract the objects based on color. 

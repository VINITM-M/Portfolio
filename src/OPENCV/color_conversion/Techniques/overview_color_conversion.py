# ========================================================================================================================================================================
#                                               COLOUR CONVERSION
# ======================================================================================================================================================================

import cv2 

# Read original image (BGR)
img = cv2.imread("car.jpg")

cv2.cvtColor() #changes the channel arrangement in the image array.
cv2.imshow() #interprets the array as BGR when displaying a normal three-channel image.

cv2.namedWindow("Original Image", cv2.WINDOW_NORMAL)
cv2.resizeWindow("Original Image", 700, 700)

cv2.imshow("Original Image", img)

# ====================================================================================
#                               BGR to RGB
# ====================================================================================

rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB) 


# ====================================================================================
#                               RGB to BGR
# ====================================================================================

bgr = cv2.cvtColor(img, cv2.COLOR_RGB2BGR)

# ====================================================================================
#                               GRAY SCALE
# ====================================================================================

gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# ====================================================================================
#                               HSV SCALE
# ====================================================================================

hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)

print("BGR Pixel:", img[100, 100])
print("HSV Pixel:", hsv[100, 100])

# ====================================================================================
#                               LAB SCALE
# ====================================================================================


lab = cv2.cvtColor(img, cv2.COLOR_BGR2LAB) 

print("Original Pixel value: ", img[100, 100]) 
print("LAB pixel value: ", lab[100, 100])

# Separate LAB channels
L, a, b = cv2.split(lab)

print("Lightness:", L[100, 100])
print("Green-Red:", a[100, 100])
print("Blue-Yellow:", b[100, 100])

cv2.imshow("LAB Image", lab)  

cv2.waitKey(0) 
cv2.destroyAllWindows()


# ====================================================================================
#                           YCrCb HSV SCALE
# ====================================================================================

yrcb = cv2.cvtColor(img, cv2.COLOR_BGR2YCrCb)
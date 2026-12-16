import cv2

img = cv2.imread(IMAGE_PATH) 
cv2.imshow ("Original Image", img) 

#======================================================================================================================================================================
#                                   HSV BASED color extraction
#======================================================================================================================================================================

#What is HSV ? 
#   HSV conversion is applied to every individual pixel in the image.
#   HSV represents a color using three properties:

#   H (Hue): What color is it? Red, green, blue, etc.
#   S (Saturation): How strong or faded is that color?
#   V (Value): How bright is that color?

hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV) 
cv2.imshow ("HSV Image", hsv) 


#What the output HSV image says here ? 
#   Image has seprated  from brightness information. so that it's easier to extract the objects based on color.  
#   it's speaks about single color in image  


#======================================================================================================================================================================
#                                      LAB BASED color extraction
#================================================================================================================================================================---------

#What is LAB ? 
# LAB speaks about a color how it visualizes for human vision:
# What are the color visualizes for human vision G-R and B-Y 
# LAB: How light is the color, and where does it lie between green/red and blue/yellow?


lab = cv2.cvtColor(img, cv2.COLOR_BGR2LAB)


#=====================================================
#    Modify one channel and merge back to RGB
#=====================================================

# We separated all three channels (L, A, and B).
# The L channel shows how the image looks using only lightness (brightness), while the color values (A and B) remain untouched.
# This allows us to alter only the lighting without affecting the image's colors.
# When lightness increases, shadows become brighter (less dark); when lightness decreases, shadows become darker.

# Modify the lightness of image increase lightness by 50 and decrease the lightness by 50  
print("Single pixel in Image of lsv", lab[0,0])

l, a, b = cv2.split(lab) 

brightness_image = cv2.add(l, 100)
darker_image = cv2.subtract(l, 50)

# Merge the brightness image to the original image 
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

#======================================================================================================================================================================
#                                      YCrCB BASED color extraction
#================================================================================================================================================================---------

yrcb = cv2.cvtColor(img, cv2.COLOR_BGR2YCrCb)

cv2.namedWindow("YCrCb Image",cv2.WINDOW_NORMAL)
cv2.imshow("YCrCb Image", yrcb) 

#=====================================================
#       Modify one channel and merge back to RGB
#=====================================================

y, cr, cb = cv2.split(yrcb)

# Decrease the brighntess of the specific channel 
darker_image = cv2.subtract(y, 100) 

darker_ycrcb = cv2.merge([darker_image, cr, cb]) 

cv2.namedWindow("Darker Image" ,cv2.WINDOW_NORMAL)
cv2.imshow("Darker Image", darker_ycrcb) 

cv2.waitKey(0)
cv2.destroyAllWindows()
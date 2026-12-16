,# ------------------------------------Image Showcase-------------------------------------------------

# import cv2

# img = cv2.imread("car.jpg")   # reads the image 

# cv2.namedWindow("My Car", cv2.WINDOW_NORMAL) # says named window along with it says we can edit in our mouse 
# cv2.imshow("My Car", img)   # it's display the image 

# cv2.waitKey(0)    #it stays the window unitl indefinetely unitl keyboard inteedrprut 
# cv2.destroyAllWindows()   # it's close the all windowsdows()


# # ------------------------------------Resize window ------------------------------------------------

# import cv2 

# img = cv2.imread('car.jpg') 

# cv2.namedWindow("My Car", cv2.WINDOW_NORMAL)
# cv2.resizeWindow("My Car", 800, 600)

# cv2.imshow("My Car", img)

# cv2.waitKey(0)
# cv2.destroyAllWindows()


# #------------------------------------Image Properties ------------------

# import cv2 

# img = cv2.imread('car.jpg') 

# #image shape and size 
#img.shape describes the structure of the image.

# print("Shape of image :",img.shape) #showcasing the image shape(height, width, channels)

# #Multiply shape of image like width * height 
# print("Total pixels:", img.shape[0] * img.shape[1])
# print("Total bytes of image", img.size) #says the total bytes or size of image

# #Data type of image 
# print("Image datatype: ", img.dtype)

# #Extraction of specific pixel value from image 
# print("Extraction of pixel values from Image at position of (0,0): ", img[0, 0]) 

# # IMAGE MATRIX
# print("Image Matrix:")
# print(img)

# # CHANNELS
# Channels = ""
# if img.ndim == 2:
#     channels = "GrayScale" 
    
# else:
#     channels = "RGB" 
    
# print(channels)

# # RESOLUTION
# height, width = img.shape[:2]
# print("Resolution:", width, "x", height)

# #BIT Depth 
# print("Bits depth per channel: ", img.dtype.itemsize * 8)  # channel R, G, B each are channels 
# print("Bits depth per pixel: ", img.dtype.itemsize  * 8 * 3 )

# #image size in RAM 
# print("RAM Size(Bytes): ", img.nbytes)
# print("RAM size(MB): ", img.nbytes / (1024 * 1024)) 


# #------------------------------------Image Co-ordinates ------------------

# # Image coordinates are written (x, y), but NumPy array indexing uses [row, column], which means [y, x]
# # img[y, x] accesses the actual pixel values stored inside that structure.

# import cv2 

# img = cv2.imread("car.jpg") 
# x = 100 ; y = 100 

# pixel = img[y, x] 
# print("Image Pixel of particular position: ", pixel)

# #------------------------------------ Accessing individual pixel values from image ------------------

# x = 200
# y = 100

# blue = img[y, x, 0]
# green = img[y, x, 1]
# red = img[y, x, 2]

# print("Blue:", blue)
# print("Green:", green)
# print("Red:", red)

# #------------------------------------------------------Image Operations ----------

# import cv2

# # Read image
# img = cv2.imread("car.jpg")

# print("Original Image Shape:", img.shape)

# # ==========================================
# # 1. PIXEL ACCESS
# # ==========================================

# # Access pixel at row 100, column 200
# pixel = img[100, 200]

# print("Pixel BGR:", pixel)

# # Access individual channels
# b, g, r = img[100, 200]

# print("Blue:", b)
# print("Green:", g)
# print("Red:", r)


# # ==========================================
# # 2. SLICING
# # ==========================================

# # Extract rows 100 to 199
# # Extract columns 200 to 399

# sliced = img[100:200, 200:400]

# print("Sliced Image Shape:", sliced.shape)


# # ==========================================
# # 3. CROPPING
# # ==========================================

# # Crop a rectangular portion of the image

# cropped = img[100:400, 200:600]

# print("Cropped Image Shape:", cropped.shape)

# # ==========================================
# # 4. ROI (REGION OF INTEREST)
# # ==========================================

# x  = 100  ; y = 200 
# w = 100  ; h = 50 

# cropped_img = img[y : y + h, x:x+w] 
# print("Region of Intrest: ", cropped_img.shape)

# cv2.Window()
# cv2.waitKey(0)

# # ==========================================
# # 5. SPLIT CHANNELS
# # ==========================================

# # Split BGR image into individual channels

# b, g, r = cv2.split(img)

# print("Blue Channel Shape:", b.shape)
# print("Green Channel Shape:", g.shape)
# print("Red Channel Shape:", r.shape) 

# # ==========================================
# # 7. COPY
# # ==========================================

# import cv2 

# img = cv2.imread('car.jpg')


# copy_img = img[100:300, 100:300].copy() 
# copy_img[0, 0] = [0, 0, 250] 

# print("Original Pixel:", img[100, 100])
# print("Copy Pixel:", copy_img[0, 0])   


# ==========================================
# 7. COLOUR CONVERSION
# ========================================== 

# cv2.cvtColor() changes the channel arrangement in the image array.
# cv2.imshow() interprets the array as BGR when displaying a normal three-channel image.

# import cv2 

# # Read original image (BGR)
# img = cv2.imread("car.jpg")

# cv2.namedWindow("Original Image", cv2.WINDOW_NORMAL)
# cv2.resizeWindow("Original Image", 700, 700)

# cv2.imshow("Original Image", img)

# # 1 ------------------------------------- BGR to RGB ------------------------------
# rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB) 

# cv2.namedWindow("RGB Image", cv2.WINDOW_NORMAL)
# cv2.resizeWindow("RGB Image", 700, 700)

# cv2.imshow("RGB Image", rgb)

# # 2------------------------------------- RGB to BGR------------------------------
# bgr = cv2.cvtColor(img, cv2.COLOR_RGB2BGR)

# cv2.namedWindow("BGR Image", cv2.WINDOW_NORMAL)
# cv2.resizeWindow("BGR Image", 700, 700)

# cv2.imshow("BGR Image", bgr)  

# # 3------------------------------------- GRAY SCALE------------------------------

# gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# cv2.namedWindow("GRAY Image", cv2.WINDOW_NORMAL)
# cv2.resizeWindow("GRAY Image", 700, 700)

# cv2.imshow("GRAY Image", gray)  

# # 3------------------------------------- HSV SCALE------------------------------

# hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)

# cv2.namedWindow("HSV Image", cv2.WINDOW_NORMAL)
# cv2.resizeWindow("HSV Image", 700, 700)


# print("BGR Pixel:", img[100, 100])
# print("HSV Pixel:", hsv[100, 100])

# cv2.imshow("HSV Image", gray)  

# cv2.waitKey(0) 
# cv2.destroyAllWindows()

# 3------------------------------------- LAB SCALE------------------------------

import cv2 

img = cv2.imread('car.jpg')

lab = cv2.cvtColor(img, cv2.COLOR_BGR2LAB) 

cv2.namedWindow("LAB Image", cv2.WINDOW_NORMAL)
cv2.resizeWindow("LAB Image", 700, 700)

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
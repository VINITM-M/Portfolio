# ======================================= Image Showcase================================================================== 
import cv2

img = cv2.imread('D:\Projects\OPENCV\assets\car.jpg')   # reads the image 

cv2.namedWindow("My Car", cv2.WINDOW_NORMAL) # says named window along with it says we can edit in our mouse 
cv2.imshow("My Car", img)   # it's display the image 

cv2.waitKey(0)    #it stays the window unitl indefinetely unitl keyboard inteedrprut 
cv2.destroyAllWindows()   # it's close the all windowsdows()


# ======================================= Resize window ================================================================== 


cv2.namedWindow("My Car", cv2.WINDOW_NORMAL)
cv2.resizeWindow("My Car", 800, 600)


# ======================================= Image Details ================================================================== 
 
#img.shape describes the structure of the image.
#img.size describes the size of image occupied in Storage(RAM)

print("Shape of image :",img.shape) #showcasing the image shape(height, width, channels
print("Total bytes of image", img.size) #says the total bytes or size of image

#Multiply shape of image like width * height will get number of pixels in image
print("Total pixels:", img.shape[0] * img.shape[1])

#Data type of image 
print("Image datatype: ", img.dtype)

#Extraction of specific pixel value from image
print("Extraction of pixel values from Image at position of (0,0): ", img[0, 0]) 

#IMAGE MATRIX
print("Image Matrix:", img)

# CHANNELS
Channels = ""
if img.ndim == 2:
    channels = "GrayScale" 
    
else:
    channels = "RGB" 
    
print(channels)

# RESOLUTION
height, width = img.shape[:2]
print("Resolution:", width, "x", height)

#BIT Depth 
print("Bits depth per channel: ", img.dtype.itemsize * 8)  # channel R, G, B each are channels 
print("Bits depth per pixel: ", img.dtype.itemsize  * 8 * 3 )

#image size in RAM 
print("RAM Size(Bytes): ", img.nbytes)
print("RAM size(MB): ", img.nbytes / (1024 * 1024)) 


#======================================= Image Co-ordinates ================================================================== 

# Image coordinates are written (x, y), but NumPy array indexing uses [row, column], which means [y, x]
# img[y, x] accesses the actual pixel values stored inside that structure.


x = 100 ; y = 100 

pixel = img[y, x] 
print("Image Pixel of particular position: ", pixel)

# =======================================  Accessing individual pixel values from image ======================================= 

x = 200
y = 100

blue = img[y, x, 0]
green = img[y, x, 1]
red = img[y, x, 2]

print("Blue:", blue)
print("Green:", green)
print("Red:", red)

# ======================================= Image Operations ================================================================== 

print("Original Image Shape:", img.shape)

# ==========================================
# 1. PIXEL ACCESS
# ==========================================

# Access pixel at row 100, column 200
pixel = img[100, 200]

print("Pixel BGR:", pixel)

# Access individual channels
b, g, r = img[100, 200]

print("Blue:", b)
print("Green:", g)
print("Red:", r)

# ==========================================
# 2. SLICING
# ==========================================

# Extract rows 100 to 199
# Extract columns 200 to 399
sliced = img[100:200, 200:400]
print("Sliced Image Shape:", sliced.shape)

# ==========================================
# 3. CROPPING
# ==========================================

# Crop a rectangular portion of the image
cropped = img[100:400, 200:600]
print("Cropped Image Shape:", cropped.shape)

# ==========================================
# 4. ROI (REGION OF INTEREST)
# ==========================================

x  = 100  ; y = 200 
w = 100  ; h = 50 

cropped_img = img[y : y + h, x:x+w] 
print("Region of Intrest: ", cropped_img.shape)

# ==========================================
# 5. SPLIT CHANNELS
# ==========================================

# Split BGR image into individual channels
b, g, r = cv2.split(img)

print("Blue Channel Shape:", b.shape)
print("Green Channel Shape:", g.shape)
print("Red Channel Shape:", r.shape) 

# ==========================================
# 6. COPY
# ==========================================

copy_img = img[100:300, 100:300].copy() 
copy_img[0, 0] = [0, 0, 250] 

print("Original Pixel:", img[100, 100])
print("Copy Pixel:", copy_img[0, 0]) 
from PIL import Image 

IMAGE_PATH = 'D:\Projects\OPENCV\assets\car.jpg'
img = Image.open(IMAGE_PATH)

# ======================================= History ========================================================================

with open(IMAGE_PATH, "rb") as f:
    data = f.read() 

# #total number of bytes in the file, which is the file size on disk.

print(len(data))  
print(data[:4]) 

# they used djpeg with hundred of lines they wrote converted in pixel values ,
# pil used to convert to pixels values easily ppm acts as store those values 

# ======================================= Read with PIL  ========================================================================

print(img.format)    # 'JPEG'
print(img.size)       # (width, height), e.g. (1920, 1080). Width comes first
print(img.mode)          # 'RGB', 'L', or 'CMYK'

#suppose if the image has grayscale to convert to RGB

img = img.convert("RGB")
x, y = 200, 100
print(img.getpixel((x,y))) 

# getpixel((2, 1)) 
# means x=2 (column 2) and y=1 (row 1)

img.show()      # opens it in your system's image viewer
img.close()

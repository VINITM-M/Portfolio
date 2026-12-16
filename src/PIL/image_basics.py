
from pathlib import Path

IMAGE_PATH = str(Path(__file__).resolve().parents[2] / "assets" / "car.jpg")

# -------------------------------History ---------------------------

# with open(IMAGE_PATH, "rb") as f:
#     data = f.read() 

# #total number of bytes in the file, which is the file size on disk.
# print(len(data))  
# print(data[:4]) 

# they used djpeg with hundred of lines they wrote converted in pixel values ,
# pil used to convert to pixels values easily ppm acts as store those values 





# -------------------------------Read with PIL  ---------------------------

# from PIL import Image 
# img = Image.open(IMAGE_PATH)

# print(img.format)    # 'JPEG'
# print(img.size)       # (width, height), e.g. (1920, 1080). Width comes first
# print(img.mode)          # 'RGB', 'L', or 'CMYK'

# #suppose if the image has grayscale to convert to RGB 
# img = img.convert("RGB")
# x, y = 200, 100
# print(img.getpixel((x,y))) 

# # getpixel((2, 1)) 
# # means x=2 (column 2) and y=1 (row 1)
# # i = (y \times \text{width} + x) \times C = (1 \times 3 + 2) \times 1 = 5
# # raw[5] = 60 

# # img.show()      # opens it in your system's image viewer
# # img.close()


img = img.resize((640, 480)) 
print(img)

from pathlib import Path
from PIL import Image 

IMAGE_PATH = str(Path(__file__).resolve().parents[2] / "assets" / "car.jpg")

img = Image.open(IMAGE_PATH) 

#------------------------------------Image fundamentals ----- 

# print("Format of Image", img.format) 
# print("Size of image", img.size)  #(width , height) 
# print("Mode of Image ", img.mode)  #says RGB or GrayScale 

# img.load() 
# ram_bytes = len(img.tobytes())
# print("Ram Bytes", ram_bytes) 

# if img.mode != 'RGB':
#     img = img.convert("RGB") 
#     print("Image is converted into RGB") 

# else:
#     print("Image is already in RGB") 


#-----Resize of Img  generally -- 

from PIL import Image

img = Image.open(IMAGE_PATH)
img.resize((240, 240))

# --------------------------Upscaling: 2x------------------------

width, height = img.size

upscaled = img.resize(
    (width * 2, height * 2),
    Image.Resampling.NEAREST
)
print("Upscaled size:", upscaled.size)
upscaled.show()

# --------------------------# Downscaling: 2x smaller------------------------

width, height = img.size

downscaled = img.resize(
    (width // 2, height // 2),
    Image.Resampling.NEAREST
)

print("Downscaled size:", downscaled.size)
downscaled.show()


#=------------------------------Bilinear Interpolation-------------

width, height = img.size 

upscaled = img.resize((width*2, height*2), Image.Resampling.BILINEAR) 
print("Upscaled size:", upscaled.size)
upscaled.show()

#--------------------

#Hidden Message in Image
from PIL import Image
img = Image.open("bird.jpeg")
pixels = list(img.getdata())
bits = [p[0] & 1 for p in pixels [ :8]]
msg = "".join(str(b) for b in bits)
print("Hidden bits:", msg)

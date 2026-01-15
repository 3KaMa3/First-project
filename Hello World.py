from PIL import Image, ImageDraw, ImageFont

# Open and display image
img = Image.open("cat.jpg")

# Draw text on the image
draw = ImageDraw.Draw(img)
text = "Hello World!"
text_position = (10, 10)  # x, y coordinates
text_color = (255, 255, 255)  # white color (R, G, B)

# Try to use a nice font, fallback to default if not available
try:
    font = ImageFont.truetype("arial.ttf", 40)
except:
    font = ImageFont.load_default()

draw.text(text_position, text, fill=text_color, font=font)
img.show()
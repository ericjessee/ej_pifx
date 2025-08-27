import sys
from lib_1_8tft import *
from PIL import  Image, ImageDraw, ImageFont
import time

if __name__=="__main__":
    MESSAGE = "Hello World! How are you today?"
    SCROLL_SPEED = 50
    disp = init_st7735()
    # Initialize display.
    disp.begin()

    WIDTH = disp.width
    print(WIDTH)
    HEIGHT = disp.height
    print(HEIGHT)

    img = Image.new('RGB', (WIDTH, HEIGHT), color=(0, 0, 0))

    draw = ImageDraw.Draw(img)

    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 30)

    x1, y1, x2, y2 = font.getbbox(MESSAGE)
    size_x = x2 - x1
    size_y = y2 - y1

    text_x = WIDTH
    text_y = (HEIGHT - size_y) // 2

    t_start = time.time()

    while True:
        x = (time.time() - t_start) * SCROLL_SPEED
        x %= (size_x + WIDTH)
        draw.rectangle((0, 0, WIDTH, HEIGHT), (0, 0, 0))
        draw.text((int(text_x - x), text_y), MESSAGE, font=font, fill=(255, 255, 255))
        disp.display(img)

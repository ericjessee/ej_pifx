import sys
import st7735
from PIL import Image, ImageDraw, ImageFont

# Create ST7735 LCD display class.
def init_st7735():
    disp = st7735.ST7735(
        port=0,
        cs=st7735.BG_SPI_CS_BACK,  # BG_SPI_CS_BACK or BG_SPI_CS_FRONT. BG_SPI_CS_FRONT (eg: CE1) for Enviro Plus
        dc="GPIO24",                 # "GPIO9" / "PIN21". "PIN21" for a Pi 5 with Enviro Plus
        rst="GPIO25",
        backlight="GPIO22",          # "PIN18" for back BG slot, "PIN19" for front BG slot. "PIN32" for a Pi 5 with Enviro Plus
        rotation=270,
        invert=False,
        spi_speed_hz=4000000
    )
    return disp

def init_text_display():
    text_display = {}
    text_display["disp"] = init_st7735()
    WIDTH = text_display["disp"].width
    HEIGHT = text_display["disp"].height
    text_display["img"] = Image.new('RGB', (WIDTH, HEIGHT), color=(0, 0, 0))
    text_display["draw"] = ImageDraw.Draw(text_display["img"])
    text_display["font"] = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 15)  
    return text_display
    
def print_text(text_display, msg, xpos, ypos, scale=1.0):
    x1, y1, x2, y2 = text_display["font"].getbbox(msg)
    size_x = (x2 - x1)*scale
    size_y = (y2 - y1)*scale
    text_display["draw"].rectangle((0, 0, text_display["disp"].width, text_display["disp"].height), (0, 0, 0))
    text_display["draw"].text((xpos, ypos), msg, font=text_display["font"], fill=(255, 255, 255))
    text_display["disp"].display(text_display["img"])

if __name__ == "__main__":
    #from image example
    image_file = sys.argv[1]
    disp = init_st7735()
    WIDTH = disp.width
    HEIGHT = disp.height

    # Initialize display.
    disp.begin()

    # Load an image.
    print(f"Loading image: {image_file}...")
    image = Image.open(image_file)

    # Resize the image
    image = image.resize((WIDTH, HEIGHT))

    # Draw the image on the display hardware.
    print("Drawing image")

    disp.display(image)

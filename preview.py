"""Makes an animated sheet of every emotion: python preview.py [out.gif]"""
import sys

from PIL import Image, ImageDraw

from pet import art, emotions

COLUMNS = 7
CELL = (204, 172)
PAPER = (245, 240, 232)


def sheet(loaded, tick):
    rows = (len(emotions.NAMES) + COLUMNS - 1) // COLUMNS
    image = Image.new("RGB", (COLUMNS * CELL[0], rows * CELL[1]), PAPER)
    draw = ImageDraw.Draw(image)
    for index, name in enumerate(emotions.NAMES):
        picture = emotions.frame(loaded, name, tick).resize((204, 156), Image.Resampling.NEAREST)
        x, y = (index % COLUMNS) * CELL[0], (index // COLUMNS) * CELL[1]
        image.paste(picture, (x, y), picture)
        draw.text((x + 80, y + 158), name, fill="black")
    return image


def main(target):
    loaded = art.load()
    frames = [sheet(loaded, t) for t in range(emotions.TICKS)]
    frames[0].save(target, save_all=True, append_images=frames[1:], duration=170, loop=0)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "preview.gif")

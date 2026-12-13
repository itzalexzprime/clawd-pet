"""See-through, always-on-top windows and pixel pictures."""
import tkinter as tk

from PIL import Image, ImageTk

KEY = (255, 0, 255)          # this colour is invisible and click-through
KEY_HEX = "#ff00ff"
ASPECT = 1.09                # source blocks are slightly taller than wide


def make_transparent(window):
    window.overrideredirect(True)
    window.configure(bg=KEY_HEX)
    window.attributes("-topmost", True)
    window.attributes("-transparentcolor", KEY_HEX)


def pixel_size(grid_size, scale):
    return grid_size[0] * scale, round(grid_size[1] * scale * ASPECT)


def photo(grid, scale):
    flat = Image.new("RGB", grid.size, KEY)
    flat.paste(grid, (0, 0), grid)
    return ImageTk.PhotoImage(flat.resize(pixel_size(grid.size, scale), Image.Resampling.NEAREST))


def surface(window, width, height):
    canvas = tk.Canvas(window, width=width, height=height, bg=KEY_HEX,
                       highlightthickness=0, bd=0)
    canvas.pack()
    return canvas

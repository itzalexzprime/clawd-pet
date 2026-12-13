"""Makes installer/pet.ico from the picture in assets/: python tools/make_icon.py"""
import sys
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from pet import art, screen

SIZES = [16, 24, 32, 48, 64, 128, 256]


def main():
    front = art.load().front
    big = front.resize(screen.pixel_size(front.size, 5), Image.Resampling.NEAREST)
    square = Image.new("RGBA", (256, 256), art.CLEAR)
    square.paste(big, ((256 - big.width) // 2, (256 - big.height) // 2), big)
    square.save(ROOT / "installer" / "pet.ico", sizes=[(s, s) for s in SIZES])
    square.save(ROOT / "installer" / "icon.png")


if __name__ == "__main__":
    main()

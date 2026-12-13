"""Turns the provided pictures into small pixel grids.

Every part of the pet's look is read from the files in assets/.
"""
from dataclasses import dataclass
from pathlib import Path

from PIL import Image

ASSETS = Path(__file__).resolve().parent.parent / "assets"
CLEAR = (0, 0, 0, 0)
ORANGE = (219, 118, 88, 255)
SHADE = (196, 103, 77, 255)
INK = (10, 10, 10, 255)
MUG_GREY = (178, 174, 165, 255)
PALETTE = (ORANGE, SHADE, INK, MUG_GREY, (93, 93, 88, 255), (90, 29, 49, 255))
TOLERANCE = 34 ** 2 * 3
GREY_TOLERANCE = 9 ** 2 * 3   # tight: the sticker shadow is a neutral grey

# Area of front.png covered by the character: 11 x 8 blocks, sampled 4x finer.
FRONT_BOX = (32, 32, 464, 374)
FRONT_GRID = (44, 32)


@dataclass(frozen=True)
class Art:
    front: Image.Image      # the body with its eyes
    body: Image.Image       # the same body, eyes painted over
    eyes: tuple             # top-left cell of each eye
    normal: Image.Image     # eye shapes cut from the pictures
    squint: Image.Image     # ">" (mirrored for the right eye)
    wide: Image.Image
    mug: Image.Image
    magnifier: Image.Image


def _classify(pixel):
    distance, colour = min(
        (sum((a - b) ** 2 for a, b in zip(pixel, c)), c) for c in PALETTE)
    limit = GREY_TOLERANCE if colour == MUG_GREY else TOLERANCE
    return colour if distance <= limit else CLEAR


def _pixels(image):
    access = image.load()
    return [access[x, y] for y in range(image.height) for x in range(image.width)]


def _sample(name, box, grid, palette_only=None):
    with Image.open(ASSETS / name) as source:
        small = source.convert("RGB").crop(box).resize(grid, Image.Resampling.NEAREST)
    result = Image.new("RGBA", grid, CLEAR)
    colours = [_classify(p) for p in _pixels(small)]
    if palette_only:
        colours = [c if c in palette_only else CLEAR for c in colours]
    result.putdata(colours)
    return result


def _sample_cells(name, cell):
    """Samples a whole picture with square cells and trims the empty border."""
    with Image.open(ASSETS / name) as source:
        width, height = source.size
    grid = (round(width / cell), round(height / cell))
    result = _sample(name, (0, 0, width, height), grid)
    return result.crop(result.getbbox())


def _eye(name, box, cell):
    """Cuts one eye out of a picture and returns only its dark cells."""
    grid = (round((box[2] - box[0]) / cell), round((box[3] - box[1]) / cell))
    sampled = _sample(name, box, grid)
    mask = Image.new("RGBA", grid, CLEAR)
    mask.putdata([INK if p == INK else CLEAR for p in _pixels(sampled)])
    return mask.crop(mask.getbbox())


def load():
    front = _sample("front.png", FRONT_BOX, FRONT_GRID, (ORANGE, INK))
    eyes = ((8, 8), (32, 8))
    body = front.copy()
    for x, y in eyes:
        body.paste(ORANGE, (x, y, x + 4, y + 4))
    return Art(
        front=front,
        body=body,
        eyes=eyes,
        normal=front.crop((8, 8, 12, 12)),
        squint=_eye("squint.png", (54, 109, 105, 165), 8.5),
        wide=_eye("wide_eyes.png", (112, 224, 139, 279), 8.6),
        mug=_sample_cells("mug.png", 8.6),
        magnifier=_sample_cells("magnifier.png", 7.4),
    )

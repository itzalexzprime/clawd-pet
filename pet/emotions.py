"""Draws one step of an emotion from its recipe in looks.py."""
from PIL import Image, ImageDraw

from . import art as art_module
from . import rig
from .icons import put
from .looks import LOOKS, NAMES, PROPS, TICKS

SIZE = (68, 52)
ORIGIN = (12, 20)
BLUSH = (244, 150, 160, 255)
DRIFT_STEPS = 4

__all__ = ["NAMES", "SIZE", "TICKS", "frame"]


def _at(sequence, tick):
    return sequence[tick % len(sequence)]


def _tinted(image, colour):
    result = image.copy()
    pixels = result.load()
    for y in range(result.height):
        for x in range(result.width):
            if pixels[x, y] == art_module.ORANGE:
                pixels[x, y] = colour
    return result


def _drift(canvas, extras, tick):
    for index, (icon, x, y, dx, dy) in enumerate(extras):
        phase = (tick + index) % DRIFT_STEPS
        put(canvas, icon, x + dx * phase, y + dy * phase)


def _prop_frame(picture, look, tick, facing):
    canvas = Image.new("RGBA", SIZE, art_module.CLEAR)
    shown = picture if facing > 0 else picture.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
    x = (SIZE[0] - shown.width) // 2 + _at(look.shake, tick)
    y = SIZE[1] - shown.height - 1 + _at(look.bob, tick)
    canvas.paste(shown, (x, y), shown)
    _drift(canvas, look.extras, tick)
    return canvas


def frame(art, name, tick=0, facing=1, look_at=0):
    """Returns the RGBA grid for one step of an emotion."""
    tick %= TICKS
    look = LOOKS[name]
    if name in PROPS:
        return _prop_frame(getattr(art, PROPS[name]), look, tick, facing)

    body = rig.lift_legs(art.body, _at(look.step, tick))
    body = rig.move_arms(body, *_at(look.arms, tick))
    if look.tint:
        body = _tinted(body, _at(look.tint, tick))
    bob = _at(look.bob, tick)
    squash = max(bob, 0)
    drop = (5 if look.sitting else 0) + squash
    if drop:
        body = rig.sit(body, drop)
    canvas = Image.new("RGBA", SIZE, art_module.CLEAR)
    origin = (ORIGIN[0] + _at(look.shake, tick), ORIGIN[1] + min(bob, 0))
    canvas.paste(body, origin, body)

    dx, dy = _at(look.gaze, tick)
    rig.draw_eyes(canvas, art, origin, _at(look.eyes, tick), (dx + look_at, dy + drop))
    if look.blush:
        draw = ImageDraw.Draw(canvas)
        for x in (5, 35):
            left, top = origin[0] + x, origin[1] + 14 + drop
            draw.rectangle([left, top, left + 3, top + 1], fill=BLUSH)
    for icon, x, y in look.worn:
        put(canvas, icon, origin[0] + x, origin[1] + y + drop)
    _drift(canvas, look.extras, tick)
    if name == "eat":
        put(canvas, "cookie" if tick < 4 else "bite", origin[0] + 18, 38 + tick % 2)
    return canvas

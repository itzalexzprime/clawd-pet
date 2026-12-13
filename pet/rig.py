"""Poses the body taken from the picture: legs, arms and eyes."""
from PIL import Image, ImageDraw

from . import art as art_module
from .icons import ICONS

LEG_TOP = 24
ARM_ROWS = (8, 16)
LEFT_ARM = (0, 4)
RIGHT_ARM = (40, 44)


def _leg_runs(body):
    """Column ranges of each leg, found on the bottom row."""
    runs, start = [], None
    for x in range(body.width + 1):
        solid = x < body.width and body.getpixel((x, body.height - 1))[3] > 0
        if solid and start is None:
            start = x
        elif not solid and start is not None:
            runs.append((start, x))
            start = None
    return runs


def lift_legs(body, step):
    """step 0 stands still; 1 and 2 lift alternate legs."""
    result = body.copy()
    if step:
        for index, (left, right) in enumerate(_leg_runs(body)):
            if index % 2 == step - 1:
                result.paste(art_module.CLEAR, (left, body.height - 3, right, body.height))
    return result


def move_arms(body, left_dy=0, right_dy=0):
    result = body.copy()
    top, bottom = ARM_ROWS
    for (x0, x1), dy in ((LEFT_ARM, left_dy), (RIGHT_ARM, right_dy)):
        if dy:
            arm = body.crop((x0, top, x1, bottom))
            result.paste(art_module.CLEAR, (x0, top, x1, bottom))
            result.paste(arm, (x0, top + dy), arm)
    return result


def sit(body, amount=5):
    """Shortens the legs so the body rests lower."""
    result = Image.new("RGBA", body.size, art_module.CLEAR)
    upper = body.crop((0, 0, body.width, LEG_TOP))
    legs = body.crop((0, LEG_TOP + amount, body.width, body.height))
    result.paste(upper, (0, amount))
    result.paste(legs, (0, LEG_TOP + amount), legs)
    return result


def _stamp(canvas, shape, centre_x, centre_y):
    position = (centre_x - shape.width // 2, centre_y - shape.height // 2)
    canvas.paste(shape, position, shape)


def draw_eyes(canvas, art, origin, kind, look=(0, 0)):
    """Paints one of the eye styles at both eye positions."""
    draw = ImageDraw.Draw(canvas)
    kinds = (kind, kind) if isinstance(kind, str) else kind
    for side, ((ex, ey), style) in enumerate(zip(art.eyes, kinds)):
        x = origin[0] + ex + 2 + look[0]
        y = origin[1] + ey + 2 + look[1]
        inner = 1 if side == 0 else -1
        if style in ("normal", "sad", "angry"):
            _stamp(canvas, art.normal, x, y)
            if style == "sad":
                draw.polygon([(x + 2 * inner - (inner > 0), y - 2), (x - 2 * inner - (inner < 0), y - 2),
                              (x - 2 * inner - (inner < 0), y)], fill=art_module.ORANGE)
            if style == "angry":
                draw.line([(x - 4 * inner, y - 6), (x + 2 * inner, y - 3)],
                          fill=art_module.INK, width=2)
        elif style == "squint":
            shape = art.squint if side == 0 else art.squint.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
            _stamp(canvas, shape, x, y)
        elif style == "wide":
            _stamp(canvas, art.wide, x, y)
        elif style in ("blink", "half"):
            height = 1 if style == "blink" else 2
            draw.rectangle([x - 2, y, x + 1, y + height - 1], fill=art_module.INK)
        else:
            _stamp(canvas, ICONS["eye_" + style], x, y)

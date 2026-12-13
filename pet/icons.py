"""Small pixel props that sit around the pet: hearts, tears, a laptop and so on."""
from PIL import Image

COLOURS = {
    "k": (10, 10, 10, 255), "w": (255, 255, 255, 255), "r": (226, 62, 87, 255),
    "p": (244, 150, 160, 255), "y": (250, 200, 60, 255), "b": (90, 170, 235, 255),
    "g": (178, 174, 165, 255), "d": (93, 93, 88, 255), "n": (150, 95, 45, 255),
    "c": (214, 160, 90, 255), "v": (140, 110, 220, 255), "e": (80, 200, 130, 255),
}

_SHAPES = {
    "heart": ".r.r.|rrrrr|rrrrr|.rrr.|..r..",
    "eye_heart": "rr.rr|rrrrr|.rrr.|..r..",
    "eye_star": "..y..|yyyyy|.yyy.|.y.y.",
    "eye_x": "k..k|.kk.|.kk.|k..k",
    "eye_closed": "k...k|.kkk.",
    "eye_joy": ".kkk.|k...k",
    "drop": "..b..|.bbb.|bbwbb|.bbb.",
    "tear": "bb|bb|bb",
    "zed": "vvvv|..v.|.v..|vvvv",
    "star": "..y..|.yyy.|yyyyy|.yyy.|..y..",
    "anger": "r.r|.r.|r.r",
    "bang": "rr|rr|rr|..|rr",
    "question": ".vvv.|v...v|...v.|..v..|.....|..v..",
    "note": "..kk|..k.|..k.|kkk.|kk..",
    "dots": "d.d.d",
    "cookie": "..cccc..|.ccncccc|cccccncc|cnccccc.|ccccn...|ccnccc..|.cccccc.|..cccc..",
    "bite": "..cc....|.ccn....|cccc....|cncccc..|cccccccc|ccnccncc|.cccccc.|..cccc..",
    "ball": "..rrrr..|.rrrrrr.|rrwwrrrr|rrwwrrrr|wwwwwwww|rrrrrrrr|.rrrrrr.|..rrrr..",
    "laptop": ".dddddddddddddddddd.|.dggggggggggggggggd.|.dggggggggggggggggd.|"
              ".dgggggggwwgggggggd.|.dgggggggwwgggggggd.|.dggggggggggggggggd.|"
              ".dggggggggggggggggd.|.dddddddddddddddddd.|gggggggggggggggggggg",
    "tag": ".e..e.|e....e|.e..e.",
    "snow": "b.b.b|.bbb.|bbwbb|.bbb.|b.b.b",
    "sun": "y..y..y|.y.y.y.|..yyy..|yyyyyyy|..yyy..|.y.y.y.|y..y..y",
    "bulb": ".yyy.|yywyy|yyyyy|.yyy.|.ggg.|..g..",
    "hat": "....y....|....v....|...vvv...|...yyy...|..vvvvv..|..yyyyy..|.vvvvvvv.|rrrrrrrrr",
    "dot_r": "rr|rr", "dot_y": "yy|yy", "dot_b": "bb|bb", "dot_e": "ee|ee",
    "puff": ".gg.g.|gggggg|.gggg.",
    "book": "vvvvvvvvv..vvvvvvvvv|vwwwwwwwwvvwwwwwwwwv|vwddddwwwvvwwddddwwv|"
            "vwwwwwwwwvvwwwwwwwwv|vwddddddwvvwddddddwv|vwwwwwwwwvvwwwwwwwwv|"
            "vvvvvvvvvvvvvvvvvvvv",
    "pad": "..dddddddddddd..|.dddddddddddddd.|dddwdddddddddrdd|ddwwwddddddedddb|"
           "dddwdddddddddydd|dddddd....dddddd|.dddd......dddd.",
    "band": "rrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrr|rrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrr",
    "knot": "rr...|.rrr.|..rrr|.rr..",
    "open": ".kkkk.|kkkkkk|krrrrk|.kkkk.",
    "oh": ".kk.|kkkk|.kk.",
    "smirk": ".....k|kkkkk.",
    "brace": ".vv|.v.|vv.|.v.|.vv",
    "glasses": "kkkkkkkkk....kkkkkkkkk|kkkkkkkkkkkkkkkkkkkkkk|.kwkkkkk......kwkkkkk.|"
               ".kkkkkkk......kkkkkkk.|..kkkkk........kkkkk..",
}


def _build(rows):
    lines = rows.split("|")
    image = Image.new("RGBA", (len(lines[0]), len(lines)), (0, 0, 0, 0))
    for y, line in enumerate(lines):
        for x, key in enumerate(line):
            if key in COLOURS:
                image.putpixel((x, y), COLOURS[key])
    return image


ICONS = {name: _build(rows) for name, rows in _SHAPES.items()}


def put(canvas, name, x, y):
    icon = ICONS[name]
    canvas.paste(icon, (x, y), icon)

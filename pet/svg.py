"""Writes pixel grids as SVG rectangles."""

# Proportions of one grid cell, matching the source picture's blocks.
CELL_W = 9.8
CELL_H = 10.7
FRAME_SECONDS = 0.17


def _rects(image):
    pixels = image.load()
    for y in range(image.height):
        x = 0
        while x < image.width:
            colour = pixels[x, y]
            run = 1
            while x + run < image.width and pixels[x + run, y] == colour:
                run += 1
            if colour[3]:
                yield (f'<rect x="{x * CELL_W:.1f}" y="{y * CELL_H:.1f}" '
                       f'width="{run * CELL_W:.1f}" height="{CELL_H:.1f}" '
                       f'fill="#{colour[0]:02x}{colour[1]:02x}{colour[2]:02x}"/>')
            x += run


def animated(frames):
    """One looping SVG that steps through the frames."""
    width, height = frames[0].width * CELL_W, frames[0].height * CELL_H
    count = len(frames)
    total = count * FRAME_SECONDS
    groups = "".join(
        f'<g class="f" style="animation-delay:{i * FRAME_SECONDS - total:.2f}s">'
        f'{"".join(_rects(image))}</g>'
        for i, image in enumerate(frames))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width:.1f} {height:.1f}" '
            f'shape-rendering="crispEdges"><style>.f{{visibility:hidden;'
            f'animation:s {total:.2f}s step-end infinite}}'
            f'@keyframes s{{0%{{visibility:visible}}{100 / count:.2f}%{{visibility:hidden}}}}'
            f'</style>{groups}</svg>')

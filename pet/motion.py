"""Gravity, walls and throwing. (x, y) is the point between the feet."""
from dataclasses import dataclass, replace

GRAVITY = 2400.0
BOUNCE = 0.35
MAX_THROW = 2600.0


@dataclass(frozen=True)
class Body:
    x: float
    y: float
    vx: float = 0.0
    vy: float = 0.0


@dataclass(frozen=True)
class Bounds:
    left: float
    top: float
    right: float
    floor: float


def step(body, dt, bounds):
    """Returns the moved body and the speed of any floor impact (else 0)."""
    vx, vy = body.vx, body.vy + GRAVITY * dt
    x, y = body.x + vx * dt, body.y + vy * dt
    impact = 0.0
    if x < bounds.left or x > bounds.right:
        x = min(max(x, bounds.left), bounds.right)
        vx = -vx * BOUNCE
    if y >= bounds.floor:
        y = bounds.floor
        impact = vy if vy > 200 else 0.0
        vy = -vy * BOUNCE if vy > 500 else 0.0
        vx = vx * 0.6 if abs(vx) > 40 else 0.0
    return replace(body, x=x, y=y, vx=vx, vy=vy), impact


def grounded(body, bounds):
    return body.y >= bounds.floor and body.vy == 0


def throw_velocity(samples):
    """samples are (time, x, y) points from the last part of a drag."""
    if len(samples) < 2:
        return 0.0, 0.0
    (t0, x0, y0), (t1, x1, y1) = samples[0], samples[-1]
    elapsed = max(t1 - t0, 0.001)

    def cap(value):
        return max(-MAX_THROW, min(MAX_THROW, value))

    return cap((x1 - x0) / elapsed), cap((y1 - y0) / elapsed)

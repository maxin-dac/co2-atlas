
from __future__ import annotations

from PIL import Image, ImageDraw


INK = "#0E1117"
BORDER = "#262A31"
ACCENT = "#A9713C"
ACCENT_DEEP = "#8A5A2C"
ACCENT_LIGHT = "#D9A05B"
GOLD = "#E8A33D"

SIZE = 256          
SS = 4              
CANVAS = SIZE * SS


def bezier(p0: tuple[float, float], p1: tuple[float, float],
           p2: tuple[float, float], steps: int = 240) -> list[tuple[float, float]]:
    
    points = []
    for i in range(steps + 1):
        u = i / steps
        x = (1 - u) ** 2 * p0[0] + 2 * (1 - u) * u * p1[0] + u ** 2 * p2[0]
        y = (1 - u) ** 2 * p0[1] + 2 * (1 - u) * u * p1[1] + u ** 2 * p2[1]
        points.append((x, y))
    return points


def stroke(draw: ImageDraw.ImageDraw, points: list[tuple[float, float]],
           width: float, color: str) -> None:
    
    radius = width / 2
    for x, y in points:
        draw.ellipse((x - radius, y - radius, x + radius, y + radius), fill=color)


def main() -> None:
    img = Image.new("RGBA", (CANVAS, CANVAS), INK)
    draw = ImageDraw.Draw(img)

    
    inset, radius = 6 * SS, 54 * SS
    draw.rounded_rectangle((inset, inset, CANVAS - inset, CANVAS - inset),
                           radius=radius, fill=INK, outline=BORDER,
                           width=2 * SS)

    
    curve = bezier((0.155 * CANVAS, 0.585 * CANVAS),
                   (0.44 * CANVAS, 0.155 * CANVAS),
                   (0.845 * CANVAS, 0.205 * CANVAS))
    stroke(draw, curve, 15 * SS, GOLD)

    
    bar_w, gap, bottom = 33 * SS, 12 * SS, CANVAS - 26 * SS
    heights = (62 * SS, 98 * SS, 138 * SS)
    colors = (ACCENT_DEEP, ACCENT, ACCENT_LIGHT)
    x = 62 * SS
    for height, color in zip(heights, colors, strict=True):
        draw.rounded_rectangle((x, bottom - height, x + bar_w, bottom),
                               radius=10 * SS, fill=color)
        x += bar_w + gap

    img = img.resize((SIZE, SIZE), Image.LANCZOS)
    out = "assets/logo.png"
    img.save(out)
    print(f"logo régénéré : {out} ({SIZE}x{SIZE})")


if __name__ == "__main__":
    main()

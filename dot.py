"""Draw the exact sequence of rebounds, keeping the original dot.py entry point."""

import argparse

import pygame

from billiard.assets import load
from billiard.geometry import path, predict

# Defaults from the original trail demonstration.
m, n = 5, 1
a, b = 4, 3
SCALE = 1.0


def draw_table(screen, width, height, numerator, denominator):
    result = predict(width, height, numerator, denominator)
    screen.blit(load("table.png"), (0, 0))
    screen.fill((17, 36, 34), (1690, 0, 350, 914))
    pygame.draw.line(screen, (105, 204, 161), (1720, 118), (2010, 118), 3)
    title = pygame.font.Font(None, 45)
    font = pygame.font.Font(None, 34)
    white = (250, 250, 247)
    screen.blit(title.render("First pocket", True, white), (1720, 58))
    entries = [
        ("Table", f"{width} x {height}"),
        ("Slope", f"{numerator}/{denominator}"),
        ("Vertical rails", result.vertical_rails),
        ("Horizontal rails", result.horizontal_rails),
        ("Rebounds", result.rebounds),
        ("Pocket", result.pocket),
    ]
    for row, (label, value) in enumerate(entries):
        y = 150 + 64 * row
        screen.blit(font.render(label, True, white), (1720, y))
        mark = font.render(str(value), True, white)
        screen.blit(mark, mark.get_rect(topright=(2010, y)))

    # As in the original demo, the fixed illustration scales each axis separately.
    def pixel(x, y):
        return round(60 + 1570 * x / width), round(854 - 794 * y / height)

    points = iter(path(width, height, numerator, denominator))
    previous = pixel(*next(points))
    dot = load("dot.png")
    for x, y in points:
        current = pixel(x, y)
        pygame.draw.line(screen, (255, 242, 174), previous, current, 5)
        if x in (0, width) and y in (0, height):
            pygame.draw.circle(screen, (255, 220, 100), current, 27, 4)
        else:
            screen.blit(dot, dot.get_rect(center=current))
        for label, center in zip("ABCD", [(60, 854), (1630, 854), (1630, 60), (60, 60)]):
            pygame.draw.circle(screen, (30, 21, 12), center, 22)
            glyph = font.render(label, True, white)
            screen.blit(glyph, glyph.get_rect(center=center))
        previous = current
        yield current


def run(width, height, numerator, denominator, scale):
    pygame.init()
    try:
        display = pygame.display.Info()
        scale = min(scale, display.current_w / 2040, display.current_h / 914)
        size = (max(1, round(2040 * scale)), max(1, round(914 * scale)))
        window = pygame.display.set_mode(size)
        pygame.display.set_caption("Billiard — rectangular table")
        canvas = pygame.Surface((2040, 914))
        segments = draw_table(canvas, width, height, numerator, denominator)
        clock = pygame.time.Clock()
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT or (
                        event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE):
                    return
            if next(segments, None) is not None:
                window.blit(pygame.transform.smoothscale(canvas, size), (0, 0))
                pygame.display.flip()
            clock.tick(8)
    finally:
        pygame.quit()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--table", type=int, nargs=2, default=(m, n), metavar=("M", "N"))
    parser.add_argument("--slope", type=int, nargs=2, default=(a, b), metavar=("A", "B"))
    parser.add_argument("--scale", type=float, default=SCALE)
    args = parser.parse_args()
    if min(*args.table, *args.slope) <= 0 or not 0 < args.scale <= 1:
        parser.error("Use positive integers and a scale in (0, 1].")
    run(*args.table, *args.slope, args.scale)

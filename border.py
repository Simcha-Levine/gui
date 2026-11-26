import pygame
from Vec import Vec


def top(surface, color, i, size, pos):
    pygame.draw.rect(surface, color, (pos.x + i, pos.y + i, 1, size.y - i * 2))
    pygame.draw.rect(surface, color, (pos.x + i, pos.y + i, size.x - i * 2, 1))


def bottom(surface, color, i, size, pos):
    pygame.draw.rect(
        surface, color, (pos.x + size.x - 1 - i, pos.y + i, 1, size.y - i * 2)
    )
    pygame.draw.rect(
        surface, color, (pos.x + i, pos.y + size.y - 1 - i, size.x - i * 2, 1)
    )


def shadowBorder(
    surface: pygame.Surface,
    size: Vec,
    width: int,
    dir: str,
    color: tuple[int, int, int],
    pos=Vec(0, 0),
):
    step = 2 / width
    change = (255 - color[0], 255 - color[1], 255 - color[2])

    for i in range(width // 2 + 1):
        m = step * i
        newColor = (
            color[0] + int(change[0] * m),
            color[1] + int(change[1] * m),
            color[2] + int(change[2] * m),
        )
        if dir == "up":
            top(surface, newColor, i, size, pos)
        else:
            bottom(surface, newColor, i, size, pos)

    j = 0
    for i in range(width, width // 2, -1):
        m = step * j
        j += 1
        newColor = (
            color[0] + int(change[0] * m),
            color[1] + int(change[1] * m),
            color[2] + int(change[2] * m),
        )
        if dir == "up":
            top(surface, newColor, i, size, pos)
        else:
            bottom(surface, newColor, i, size, pos)

    # pygame.draw.rect(surface, newColor, (i, i, 1, size.y - i * 2))
    # pygame.draw.rect(surface, newColor, (i, i, size.x - i * 2, 1))

    # j = width - 2 - i
    # pygame.draw.rect(surface, newColor, (j, j, 1, size.y - j * 2))
    # pygame.draw.rect(surface, newColor, (j, j, size.x - j * 2, 1))

    step = 1 / width
    for i in range(width):
        m = max(step * i, 0.15)
        shade = (
            int(color[0] * m),
            int(color[1] * m),
            int(color[2] * m),
        )
        if dir == "down":
            top(surface, shade, width - i - 1, size, pos)
        else:
            bottom(surface, shade, i, size, pos)
        # pygame.draw.rect(surface, shade, (size.x - 1 - i, i, 1, size.y - i * 2))
        # pygame.draw.rect(surface, shade, (i, size.y - 1 - i, size.x - i * 2, 1))

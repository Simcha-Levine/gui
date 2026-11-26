import pygame
from pynput.mouse import Controller
from Vec import Vec
import math


def isInBox(vec, rect):
    return (
        vec[0] > rect[0]
        and vec[0] < rect[0] + rect[2]
        and vec[1] > rect[1]
        and vec[1] < rect[1] + rect[3]
    )


def distance(a: Vec, b: Vec):
    return math.sqrt(pow(abs(a.x - b.x), 2) + pow(abs(a.y - b.y), 2))


class WindowController:
    def __init__(self, barHeight, border) -> None:
        self.moving = False
        self.stretchingLeft = False
        self.stretchingDown = False
        self.startPos = (0, 0)
        self.startWin = (0, 0)
        self.mouse = Controller()
        self.barHeight = barHeight
        self.border = border

    def resize(self, engine):
        x, y = self.mouse.position
        winX, winY = pygame.display.get_window_position()
        size = Vec(
            engine.windowSize.x,
            engine.windowSize.y,
        )
        if self.stretchingLeft:
            size.x = abs(winX - x)
        if self.stretchingDown:
            size.y = abs(winY - y)

        if self.stretchingLeft or self.stretchingDown:
            engine.resize(size)

    def detect(self, event, engine):
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            mouse = pygame.mouse.get_pos()
            if mouse[1] < self.barHeight:
                self.moving = True
                self.startPos = self.mouse.position
                self.startWin = pygame.display.get_window_position()

            elif distance(Vec(mouse[0], mouse[1]), engine.windowSize) < 20:
                self.stretchingLeft = True
                self.stretchingDown = True
            elif mouse[0] > engine.width - self.border:
                self.stretchingLeft = True
            elif mouse[1] > engine.height - self.border:
                self.stretchingDown = True

        elif event.type == pygame.MOUSEBUTTONUP and event.button == 1:
            self.resize(engine)
            self.moving = False
            self.stretchingLeft = False
            self.stretchingDown = False

        elif event.type == pygame.MOUSEMOTION:
            x, y = self.mouse.position
            winX, winY = pygame.display.get_window_position()

            if self.moving:
                pygame.display.set_window_position(
                    (
                        self.startWin[0] + x - self.startPos[0],
                        self.startWin[1] + y - self.startPos[1],
                    )
                )

            rel = Vec(x - winX, y - winY)
            if distance(rel, engine.windowSize) < 20:
                pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_SIZENWSE)
            elif rel.x > engine.windowSize.x - self.border:
                pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_SIZEWE)
            elif rel.y > engine.windowSize.y - self.border:
                pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_SIZENS)
            else:
                pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_ARROW)

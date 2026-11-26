from abc import ABC, abstractmethod
import pygame
from Vec import Vec


class Elm(ABC):

    def __init__(self, pos: Vec, origin: str, size: Vec) -> None:
        super().__init__()
        self.origin = origin
        self.pos = pos
        self.size = size

    @abstractmethod
    def draw(self, surface: pygame.Surface, dt: int):
        return

    def handleEvents(self, event: pygame.Event, offset: Vec):
        return

    def onResize(self):
        return

    def getRect(self):
        v, h = self.origin.split("-")
        rect = pygame.Rect(0, 0, self.size.x, self.size.y)
        if v == "top":
            rect.y = self.pos.y
        elif v == "bottom":
            rect.y = self.pos.y - rect.height
        else:
            rect.y = self.pos.y - rect.height / 2

        if h == "left":
            rect.x = self.pos.x
        elif h == "right":
            rect.x = self.pos.x - rect.width
        else:
            rect.x = self.pos.x - rect.width / 2

        return rect

    def setSize(self, size: Vec):
        self.size.x = size.x
        self.size.y = size.y

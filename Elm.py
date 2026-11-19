from abc import ABC, abstractmethod
import pygame
from Vec import Vec


class Elm(ABC):

    def __init__(self, pos: Vec, origin: str) -> None:
        super().__init__()
        self.origin = origin
        self.pos = pos

    @abstractmethod
    def draw(self, surface: pygame.Surface):
        pass

    def set_rect_pos(self, rect: pygame.Rect):
        # rect = text.get_rect()

        v, h = self.origin.split("-")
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

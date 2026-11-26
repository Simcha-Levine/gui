import pygame
from Elm import Elm
from Vec import Vec
import useful
from EditElm import EditElm


class SimpleEditElm(EditElm):
    def __init__(self, element: Elm, selected=False) -> None:
        super().__init__(element.pos, element.size, element.origin, selected)
        self.element = element

    def setSize(self, size: Vec):
        super().setSize(size)
        self.element.setSize(size)

    def draw(self, surface: pygame.Surface, dt: int):
        self.element.draw(surface, dt)
        super().draw(surface, dt)

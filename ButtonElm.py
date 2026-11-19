from Vec import Vec
from Elm import Elm
from TextElm import TextElm
import pygame
from collections.abc import Callable


def empty():
    pass


def isInBox(vec, rect):
    return (
        vec[0] > rect.x
        and vec[0] < rect.x + rect.width
        and vec[1] > rect.y
        and vec[1] < rect.y + rect.height
    )


class ButtonElm(Elm):
    def __init__(
        self,
        content: str,
        pos: Vec,
        size: Vec,
        fontSize: int,
        color: tuple[int, int, int],
        origin: str = "top-left",
        bgColor: tuple[int, int, int] = (100, 100, 100),
        onPress=empty,
    ) -> None:
        super().__init__(pos, origin)
        self.content = content
        self.color = color
        self.bgColor = bgColor
        self.size = size

        self.textElm = TextElm(
            self.content,
            Vec(size.x / 2, size.y / 2),
            fontSize,
            self.color,
            origin="center-center",
        )
        self.plack = pygame.Surface(size.get())

        self.onPress = onPress

    def handleEvents(self, event: pygame.Event, offset: Vec):
        if event.type == pygame.MOUSEBUTTONDOWN:
            rect = self.set_rect_pos(self.plack.get_rect())
            rect.x += offset.x
            rect.y += offset.y
            mouse = pygame.mouse.get_pos()
            if isInBox(mouse, rect):
                self.onPress()

    def draw(self, surface):
        self.plack.fill(self.bgColor)

        self.textElm.draw(self.plack)
        rect = self.set_rect_pos(self.plack.get_rect())
        surface.blit(self.plack, rect)

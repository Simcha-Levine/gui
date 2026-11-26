from Vec import Vec
from Elm import Elm
from TextElm import TextElm
import pygame
from collections.abc import Callable
from border import shadowBorder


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
        origin: str = "top-left",
        color: tuple[int, int, int] = (0, 0, 0),
        bgColor: tuple[int, int, int] = (212, 208, 200),
        onPress=empty,
    ) -> None:
        super().__init__(pos, origin, size)
        self.bgColor = bgColor

        self.text = TextElm(
            content,
            Vec(size.x / 2, size.y / 2),
            fontSize,
            color,
            origin="center-center",
        )
        self.plack = pygame.Surface(size.get())

        self.onPress = onPress

        self.animLen = 30
        self.animCount = self.animLen
        self.shadeDir = "up"

    def setup(
        self,
        content: str,
        pos: Vec,
        size: Vec,
        origin: str,
        fontSize: int,
        color: tuple[int, int, int] = (0, 0, 0),
        bgColor: tuple[int, int, int] = (212, 208, 200),
    ):
        self.setContent(content)
        self.pos = pos
        self.setSize(size)
        self.text.setFontSize(fontSize)
        self.color = (color,)
        self.origin = origin
        self.bgColor = bgColor

    def setContent(self, content):
        self.text.content = content

    def getContent(self):
        return self.text.content

    def setSize(self, size):
        super().setSize(size)
        self.text.pos = Vec(size.x / 2, size.y / 2)
        self.plack = pygame.Surface(size.get())

    def handleEvents(self, event: pygame.Event, offset: Vec):
        if event.type == pygame.MOUSEBUTTONDOWN:
            rect = self.getRect()
            rect.x += offset.x
            rect.y += offset.y
            mouse = pygame.mouse.get_pos()
            if isInBox(mouse, rect):
                self.animCount = 0
                self.onPress()

    def draw(self, surface, dt):
        self.plack.fill(self.bgColor)

        if self.animCount < self.animLen:
            self.animCount += 1
            self.shadeDir = "down"
        else:
            self.shadeDir = "up"
        shadowBorder(self.plack, self.size, 5, self.shadeDir, self.bgColor)

        self.text.draw(self.plack, dt)

        rect = self.getRect()
        surface.blit(self.plack, rect)

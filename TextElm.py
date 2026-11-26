from Vec import Vec
from Elm import Elm
import pygame


class TextElm(Elm):
    def __init__(
        self,
        content: str,
        pos: Vec,
        fontSize: int,
        color: tuple[int, int, int],
        origin: str = "top-left",
        bgColor: tuple[int, int, int] | None = None,
    ) -> None:
        super().__init__(pos, origin, Vec(0, 0))
        self.content = content
        self.fontSize = fontSize
        self.color = color
        self.bgColor = bgColor
        self.font = pygame.font.Font(None, self.fontSize)

        rect = self.font.size(content)
        self.size = Vec(rect[0], rect[1])

    def draw(self, surface, dt):
        text = self.font.render(self.content, True, self.color, self.bgColor)
        t_rect = text.get_rect()
        self.size.x = t_rect.width
        self.size.y = t_rect.height
        text_rect = self.getRect()
        surface.blit(text, text_rect)
        super().draw(surface, dt)

    def setFontSize(self, size: int):
        self.fontSize = size
        self.font = pygame.font.Font(None, self.fontSize)
        self.size.y = self.font.get_linesize()

    def setSize(self, size: Vec):
        return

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
        super().__init__(pos, origin)
        self.content = content
        self.fontSize = fontSize
        self.color = color
        self.bgColor = bgColor
        self.font = pygame.font.Font(None, self.fontSize)

    def draw(self, surface):
        text = self.font.render(self.content, True, self.color, self.bgColor)
        text_rect = self.set_rect_pos(text.get_rect())
        surface.blit(text, text_rect)

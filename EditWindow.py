import pygame
from EditElm import EditElm
from Elm import Elm
from Panel import Panel
from CanvasElm import CanvasElm
from Vec import Vec
import useful
from EditPanel import EditPanel
from border import shadowBorder
from TextElm import TextElm


class EditWindow(EditPanel):
    def __init__(
        self,
        pos: Vec,
        size: Vec,
        origin: str = "top-left",
        bgColor: tuple[int, int, int] = (212, 208, 200),
        selected=False,
    ) -> None:
        super().__init__(pos, size, origin, bgColor, selected, border=False)
        self.border = 5
        self.titleBarHeight = 30

    def setSize(self, size: Vec):
        super().setSize(size)

    def draw(self, surface: pygame.Surface, dt: int):
        shadowBorder(
            surface,
            Vec(
                self.size.x + self.border * 2,
                self.size.y + self.border * 2 + self.titleBarHeight,
            ),
            self.border,
            "up",
            self.bgColor,
            pos=Vec(
                self.pos.x - self.border, self.pos.y - self.border - self.titleBarHeight
            ),
        )
        pygame.draw.rect(
            surface,
            (0, 0, 255),
            (
                self.pos.x,
                self.pos.y - self.titleBarHeight,
                self.size.x,
                self.titleBarHeight,
            ),
        )

        title = TextElm(
            "window",
            Vec(
                self.pos.x + self.size.x / 2,
                self.pos.y - self.titleBarHeight / 2,
            ),
            30,
            (255, 255, 255),
            origin="center-center",
        )
        title.draw(surface, dt)
        super().draw(surface, dt)

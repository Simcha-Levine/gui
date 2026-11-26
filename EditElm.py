import pygame
from Elm import Elm
from Vec import Vec
import useful


class EditElm(Elm):
    def __init__(self, pos: Vec, size: Vec, origin: str, selected=False) -> None:
        self.selected = selected
        self.grabbingZone = 7
        self.dragging = False
        self.selectOp = "move"
        self.moveOffset = Vec(0, 0)
        super().__init__(pos, origin, size)

    def draw(self, surface: pygame.Surface, dt: int):
        if self.selected:
            rect = self.getRect()
            pygame.draw.rect(surface, (0, 0, 255), rect, width=1)

            pygame.draw.rect(
                surface,
                (0, 0, 255),
                (self.pos.x - 5, self.pos.y - 5, 10, 10),
                width=3,
            )
            pygame.draw.circle(
                surface,
                (0, 0, 255),
                self.getCorner().get(),
                self.grabbingZone,
                width=3,
            )

    def resize(self, pos: Vec):
        v, h = self.origin.split("-")
        newSize = Vec(self.size.x, self.size.y)
        if v == "center":
            newSize.y = abs(pos.y - self.pos.y) * 2
        else:
            newSize.y = abs(pos.y - self.pos.y)

        if h == "center":
            newSize.x = abs(pos.x - self.pos.x) * 2
        else:
            newSize.x = abs(pos.x - self.pos.x)
        self.setSize(newSize)

    def setSize(self, size: Vec):
        super().setSize(size)

    def getCorner(self):
        rect = self.getRect()
        o = self.origin

        if (
            o == "top-left"
            or o == "top-center"
            or o == "center-left"
            or o == "center-center"
        ):
            return Vec(rect[0] + rect[2], rect[1] + rect[3])
        elif o == "bottom-left" or o == "bottom-center":
            return Vec(rect[0] + rect[2], rect[1])
        elif o == "bottom-right" or o == "center-right":
            return Vec(rect[0], rect[1])
        else:
            return Vec(rect[0], rect[1] + rect[3])

    def handleEvent(self, event: pygame.Event, mouse: Vec):
        if event.type == pygame.MOUSEBUTTONDOWN:
            self.dragging = True
            rect = self.getRect()
            corner = self.getCorner()
            if useful.distance(mouse, corner) < self.grabbingZone:
                self.selected = True
                self.selectOp = "resize"
            elif useful.isInBox(mouse, rect):
                self.selected = True
                self.selectOp = "move"
                self.moveOffset = Vec(mouse.x - self.pos.x, mouse.y - self.pos.y)
            else:
                self.dragging = False
                self.selected = False
        elif event.type == pygame.MOUSEBUTTONUP:
            self.dragging = False
        elif event.type == pygame.MOUSEMOTION:
            if self.dragging and self.selected:
                if self.selectOp == "move":
                    self.pos.x = mouse.x - self.moveOffset.x
                    self.pos.y = mouse.y - self.moveOffset.y
                elif self.selectOp == "resize":
                    self.resize(mouse)
        if self.selected:
            return self

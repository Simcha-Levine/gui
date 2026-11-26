import pygame
from Elm import Elm
from Vec import Vec


class Panel(Elm):
    def __init__(
        self,
        pos: Vec,
        size: Vec,
        origin: str = "top-left",
        bgColor: tuple[int, int, int] = (212, 208, 200),
    ) -> None:
        super().__init__(pos, origin, size)
        self.elements: dict[str, Elm] = {}
        self.plack = pygame.Surface(self.size.get())
        self.bgColor = bgColor

    def handleEvents(self, event: pygame.Event, offset: Vec):
        rect = self.getRect()
        offset = Vec(rect.x + offset.x, rect.y + offset.y)
        for element in self.elements.values():
            element.handleEvents(event, offset)

    def setSize(self, size):
        super().setSize(size)
        self.plack = pygame.Surface(size.get())

    def draw(self, surface: pygame.Surface, dt: int):
        self.plack.fill(self.bgColor)

        pygame.draw.rect(
            self.plack, (100, 100, 100), (0, 0, self.size.x, self.size.y), width=1
        )

        for element in self.elements.values():
            element.draw(self.plack, dt)

        rect = self.getRect()
        surface.blit(self.plack, rect)

    def addElement(self, key: str, element: Elm):
        self.elements[key] = element

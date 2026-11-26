import pygame
from EditElm import EditElm
from Vec import Vec


class EditPanel(EditElm):
    def __init__(
        self,
        pos: Vec,
        size: Vec,
        origin: str = "top-left",
        bgColor: tuple[int, int, int] = (212, 208, 200),
        selected=False,
        border=True,
    ) -> None:
        super().__init__(pos, size, origin, selected)
        self.plack = pygame.Surface(self.size.get())
        self.bgColor = bgColor
        self.elements: list[EditElm] = []
        self.border = border

    def setSize(self, size: Vec):
        super().setSize(size)
        self.plack = pygame.Surface(self.size.get())

    def draw(self, surface: pygame.Surface, dt: int):
        self.plack.fill(self.bgColor)

        for element in self.elements:
            element.draw(self.plack, dt)

        if self.border:
            pygame.draw.rect(
                self.plack, (100, 100, 100), (0, 0, self.size.x, self.size.y), width=1
            )

        rect = self.getRect()
        surface.blit(self.plack, rect)

        super().draw(surface, dt)

    def handleEvent(self, event: pygame.Event, mouse: Vec):
        elm = None
        for element in reversed(self.elements):
            elm = element.handleEvent(
                event, Vec(mouse.x - self.pos.x, mouse.y - self.pos.y)
            )
            if elm:
                return elm

        return super().handleEvent(event, mouse)

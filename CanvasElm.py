from Vec import Vec
from Elm import Elm
import pygame
from border import shadowBorder


def empty_render(surface, dt):
    pass


def empty_events(event, mousePos):
    pass


def isInBox(vec, rect):
    return (
        vec[0] > rect.x
        and vec[0] < rect.x + rect.width
        and vec[1] > rect.y
        and vec[1] < rect.y + rect.height
    )


MOUSE_EVENTS = (
    pygame.MOUSEBUTTONDOWN,
    pygame.MOUSEBUTTONUP,
    pygame.MOUSEMOTION,
    pygame.MOUSEWHEEL,
)


class CanvasElm(Elm):
    def __init__(
        self,
        pos: Vec,
        size: Vec,
        topColor: tuple[int, int, int] = (212, 208, 200),
        origin: str = "top-left",
        handle_events=empty_events,
        render=empty_render,
    ) -> None:
        super().__init__(pos, origin, size)
        self.border = 5
        self.plack = pygame.Surface(self.size.get())
        self.handle_events = handle_events
        self.render = render
        self.topColor = topColor

    def setup(self, pos: Vec, size: Vec, topColor: tuple[int, int, int], origin: str):
        self.pos = pos
        self.setSize(size)
        self.topColor = topColor
        self.origin = origin

    def setSize(self, size):
        super().setSize(size)
        self.plack = pygame.Surface(self.size.get())

    def handleEvents(self, event: pygame.Event, offset: Vec):
        mouse = pygame.mouse.get_pos()
        rect = self.getRect()
        rect.x += offset.x
        rect.y += offset.y
        if not (event.type in MOUSE_EVENTS) or isInBox(mouse, rect):
            self.handle_events(
                event,
                Vec(mouse[0] - offset.x - self.pos.x, mouse[1] - offset.y - self.pos.y),
            )

    def draw(self, surface, dt):
        self.plack.fill((200, 200, 200))

        shadowBorder(
            surface,
            Vec(self.size.x + self.border * 2, self.size.y + self.border * 2),
            self.border,
            "down",
            self.topColor,
            pos=Vec(self.pos.x - self.border, self.pos.y - self.border),
        )
        self.render(self.plack, dt)
        rect = self.getRect()
        surface.blit(self.plack, rect)
        super().draw(surface, dt)

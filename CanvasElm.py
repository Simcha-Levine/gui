from Vec import Vec
from Elm import Elm
import pygame


def empty_render(surface):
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
        origin: str = "top-left",
        handle_events=empty_events,
        render=empty_render,
    ) -> None:
        super().__init__(pos, origin)
        self.size = size
        self.plack = pygame.Surface(size.get())
        self.handle_events = handle_events
        self.render = render

    def handleEvents(self, event: pygame.Event, offset: Vec):
        mouse = pygame.mouse.get_pos()
        rect = self.set_rect_pos(self.plack.get_rect())
        rect.x += offset.x
        rect.y += offset.y
        if not (event.type in MOUSE_EVENTS) or isInBox(mouse, rect):
            self.handle_events(
                event,
                Vec(mouse[0] - offset.x - self.pos.x, mouse[1] - offset.y - self.pos.y),
            )

    def draw(self, surface):
        self.render(self.plack)
        rect = self.set_rect_pos(self.plack.get_rect())
        surface.blit(self.plack, rect)

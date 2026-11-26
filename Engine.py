import pygame
from TextElm import TextElm
from Elm import Elm
from ButtonElm import ButtonElm
from ToggleButton import ToggleButton
from Vec import Vec
from WindowController import WindowController
from border import shadowBorder


def empty(arg1, arg2):
    pass


class Engine:
    def __init__(
        self,
        width,
        height,
        title,
        bgColor=(212, 208, 200),
        fullScreen=False,
    ) -> None:
        self.elements: dict[str, Elm] = {}
        self.titleBarHeight = 30
        self.border = 5
        self.bgColor = bgColor

        pygame.init()

        self.fullScreen = fullScreen
        self.windowSize = Vec(0, 0)

        if fullScreen:
            self.screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
            self.windowSize = Vec(
                self.screen.width,
                self.screen.height,
            )
        else:
            self.windowSize = Vec(
                width + self.border * 2,
                height + self.titleBarHeight + self.border * 2,
            )
            self.screen = pygame.display.set_mode(self.windowSize.get(), pygame.NOFRAME)
        self.width = self.screen.width - self.border * 2
        self.height = self.screen.height - self.border * 2 - self.titleBarHeight
        self.originalSize = Vec(self.screen.width, self.screen.height)

        self.clock = pygame.time.Clock()
        self.running = True

        self.surface = pygame.Surface((self.width, self.height))
        self.dragger = WindowController(self.titleBarHeight, self.border)

        def exit():
            self.running = False

        self.exitButton = ButtonElm(
            "x",
            Vec(self.windowSize.x - 28 - self.border, self.border + 3),
            Vec(25, 25),
            30,
            onPress=exit,
        )

        self.expandButton = ToggleButton(
            "+",
            fullScreen,
            Vec(self.windowSize.x - 28 - self.border - 30, self.border + 3),
            Vec(25, 25),
            30,
            onPress=self.expand,
        )

        self.title = TextElm(
            title,
            Vec(self.windowSize.x / 2, self.titleBarHeight / 2 + self.border),
            30,
            (255, 255, 255),
            origin="center-center",
        )

    def expand(self, toggle: ToggleButton):
        self.fullScreen = toggle.state
        self.resize(self.originalSize)

    def resize(self, newSize: Vec):
        if self.fullScreen:
            self.screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
            self.expandButton.setContent("-")
        else:
            self.screen = pygame.display.set_mode(newSize.get(), pygame.NOFRAME)
            self.expandButton.setContent("+")

        self.windowSize = Vec(
            self.screen.width,
            self.screen.height,
        )
        self.width = self.screen.width - self.border * 2
        self.height = self.screen.height - self.border * 2 - self.titleBarHeight
        self.dragger.moving = False

        self.surface = pygame.Surface((self.width, self.height))
        self.exitButton.pos = Vec(self.windowSize.x - 28 - self.border, self.border + 3)
        self.expandButton.pos = Vec(
            self.windowSize.x - 28 - self.border - 30, self.border + 3
        )
        self.title.pos = Vec(
            self.windowSize.x / 2, self.titleBarHeight / 2 + self.border
        )

        for element in self.elements.values():
            element.onResize()

    def addElement(self, key: str, element: Elm):
        self.elements[key] = element

    def init(self, update=empty, bg_render=empty, fg_render=empty):
        dt = self.clock.tick(60)
        offset = Vec(self.border, self.titleBarHeight + self.border)
        while self.running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT or (
                    event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE
                ):
                    self.running = False
                else:
                    if not self.fullScreen:
                        self.dragger.detect(event, self)
                    self.exitButton.handleEvents(event, Vec(0, 0))
                    self.expandButton.handleEvents(event, Vec(0, 0))
                    for element in self.elements.values():
                        element.handleEvents(event, offset)
            update(dt)

            self.surface.fill(self.bgColor)

            bg_render(self.surface, dt)

            shadowBorder(self.screen, self.windowSize, self.border, "up", self.bgColor)
            pygame.draw.rect(
                self.screen,
                (0, 0, 255),
                (self.border, self.border, self.width, self.titleBarHeight),
            )
            self.title.draw(self.screen, 0)
            self.exitButton.draw(self.screen, dt)
            self.expandButton.draw(self.screen, dt)

            for element in self.elements.values():
                element.draw(self.surface, dt)

            fg_render(self.surface, dt)

            self.screen.blit(
                self.surface, (self.border, self.titleBarHeight + self.border)
            )
            pygame.display.flip()

        pygame.quit()

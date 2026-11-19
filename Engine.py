import pygame
from TextElm import TextElm
from ButtonElm import ButtonElm
from TextField import TextField
from CanvasElm import CanvasElm
from Vec import Vec
from DragDotection import DragDetection
from pygame._sdl2 import Window


def empty(args):
    pass


class Engine:
    def __init__(
        self,
        width,
        height,
        title,
    ) -> None:
        self.textList: dict[str, TextElm] = {}
        self.buttonList: dict[str, ButtonElm] = {}
        self.textFieldList: dict[str, TextField] = {}
        self.canvasList: dict[str, CanvasElm] = {}
        self.width = width
        self.height = height
        self.titleBarHeight = 30
        self.border = 2

        windowSize = Vec(
            width + self.border * 2, height + self.titleBarHeight + self.border
        )

        pygame.init()

        self.screen = pygame.display.set_mode(windowSize.get(), pygame.NOFRAME)
        self.clock = pygame.time.Clock()
        self.running = True

        self.surface = pygame.Surface((width, height))
        self.dragger = DragDetection(self.titleBarHeight)

        def exit():
            self.running = False

        self.exitButton = ButtonElm(
            "x",
            Vec(windowSize.x - 28, 3),
            Vec(25, 25),
            30,
            (255, 255, 255),
            onPress=exit,
        )

        self.title = TextElm(
            title,
            Vec(windowSize.x / 2, self.titleBarHeight / 2),
            30,
            (255, 255, 255),
            origin="c-c",
        )
        self.screen.fill((0, 0, 255))
        self.title.draw(self.screen)

    def addText(self, key: str, text: TextElm):
        self.textList[key] = text

    def addTextField(self, key: str, field: TextField):
        self.textFieldList[key] = field

    def addButton(self, key: str, button: ButtonElm):
        self.buttonList[key] = button

    def addCanvas(self, key: str, canvas: CanvasElm):
        self.canvasList[key] = canvas

    def init(self, update=empty, bg_render=empty, fg_render=empty):

        offset = Vec(self.border, self.titleBarHeight)
        while self.running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT or (
                    event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE
                ):
                    self.running = False
                else:
                    self.dragger.detect(event)
                    self.exitButton.handleEvents(event, Vec(0, 0))
                    for button in self.buttonList.values():
                        button.handleEvents(event, offset)
                    for field in self.textFieldList.values():
                        field.handleEvents(event, offset)
                    for canvas in self.canvasList.values():
                        canvas.handleEvents(event, offset)

            update()

            self.surface.fill((0, 0, 0))

            bg_render(self.surface)

            self.exitButton.draw(self.screen)

            for button in self.buttonList.values():
                button.draw(self.surface)

            for text in self.textList.values():
                text.draw(self.surface)

            for field in self.textFieldList.values():
                field.draw(self.surface)

            for canvas in self.canvasList.values():
                canvas.draw(self.surface)

            fg_render(self.surface)

            self.screen.blit(self.surface, (self.border, self.titleBarHeight))
            pygame.display.flip()
            self.clock.tick(60)

        pygame.quit()

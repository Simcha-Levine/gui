from Vec import Vec
from Elm import Elm
from TextElm import TextElm
import pygame
from collections.abc import Callable
from border import shadowBorder


def empty():
    pass


def isInBox(vec, rect):
    return (
        vec[0] > rect.x
        and vec[0] < rect.x + rect.width
        and vec[1] > rect.y
        and vec[1] < rect.y + rect.height
    )


class TextField(Elm):
    def __init__(
        self,
        pos: Vec,
        length: int,
        lines: int,
        fontSize: int,
        color: tuple[int, int, int],
        bgColor: tuple[int, int, int],
        topColor: tuple[int, int, int],
        origin: str = "top-left",
        onEnter=empty,
        enterMode=True,
    ) -> None:
        super().__init__(pos, origin, Vec(length, 0))
        self.color = color
        self.bgColor = bgColor
        self.lines = lines
        self.border = 5
        self.padding = 2
        self.text = TextElm(
            "",
            Vec(self.padding, self.padding),
            fontSize,
            self.color,
            origin="top-left",
        )
        height = self.text.font.get_linesize()
        self.size.y = lines * height + self.padding * 2
        self.plack = pygame.Surface(self.size.get())
        self.onEnter = onEnter
        self.focus = False
        self.curser = -1
        self.enterMode = enterMode
        self.topColor = topColor

    def setSize(self, size: Vec):
        super().setSize(size)
        height = self.text.font.get_linesize()
        self.lines = self.size.y // height
        self.size.y = height * self.lines + self.padding * 2
        self.plack = pygame.Surface(self.size.get())

    def getLetterEndPos(self, index: int):
        height = self.text.font.get_linesize()
        if self.curser < 0:
            return (self.padding, self.padding, 2, height)
        content = self.text.content
        lines = content.split("\n")
        lineIndex = 0
        sumLength = 0
        for i, line in enumerate(lines):
            sumLength += len(line) + 1
            if sumLength > index:
                lineIndex = i
                sumLength -= len(line) + 1
                break
        if content[index] == "\n":
            lineIndex += 1
        size = self.text.font.size(lines[lineIndex][: index - sumLength + 1])
        return (
            size[0] + self.padding,
            lineIndex * height + self.padding,
            2,
            height,
        )

    # def findLetter(self, pos: Vec):
    #     x = 2
    #     y = 2
    #     for index, char in enumerate(self.textElm.content):
    #         size = self.textElm.font.size(char)

    #         if char == "\n":
    #             y += self.textElm.font.size(char)[1]
    #         elif isInBox(pos, (x, y, size[0], size[1])):
    #             return index
    #         else:
    #             x += self.textElm.font.size(char)[0]

    #     return len(self.textElm.content) - 1

    def setContent(self, content):
        self.text.content = content

    def getContent(self):
        return self.text.content

    def handleEvents(self, event: pygame.Event, offset: Vec):
        if event.type == pygame.MOUSEBUTTONDOWN:
            rect = self.getRect()
            rect.x += offset.x
            rect.y += offset.y
            mouse = pygame.mouse.get_pos()
            if isInBox(mouse, rect):
                self.focus = True
            else:
                self.focus = False
        elif event.type == pygame.TEXTINPUT and self.focus:
            self.text.content += event.text
            self.curser += 1
        elif event.type == pygame.KEYDOWN and self.focus:
            if event.key == pygame.K_BACKSPACE and len(self.text.content) > 0:
                self.text.content = self.text.content[:-1]
                self.curser -= 1
            elif event.key == pygame.K_RETURN:
                if self.enterMode:
                    self.onEnter()
                else:
                    self.text.content += "\n"
                    self.curser += 1

    def draw(self, surface, dt):
        self.plack.fill(self.bgColor)

        height = self.text.font.get_linesize()
        shadowBorder(
            surface,
            Vec(
                self.size.x + self.border * 2,
                self.lines * height + (self.padding + self.border) * 2,
            ),
            self.border,
            "down",
            self.topColor,
            pos=Vec(self.pos.x - self.border, self.pos.y - self.border),
        )

        self.text.draw(self.plack, dt)
        rect = self.getRect()

        if self.focus:
            curserRect = self.getLetterEndPos(self.curser)
            pygame.draw.rect(
                self.plack,
                self.color,
                curserRect,
            )

        surface.blit(self.plack, rect)
        super().draw(surface, dt)

    def getText(self):
        return self.text.content

from Vec import Vec
from Elm import Elm
from TextElm import TextElm
import pygame
from collections.abc import Callable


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
        content: str,
        pos: Vec,
        length: int,
        lines: int,
        fontSize: int,
        color: tuple[int, int, int],
        origin: str = "top-left",
        bgColor: tuple[int, int, int] = (100, 100, 100),
        onEnter=empty,
        enterMode=True,
    ) -> None:
        super().__init__(pos, origin)
        self.color = color
        self.bgColor = bgColor
        self.length = length
        self.lines = lines
        self.textElm = TextElm(
            "",
            Vec(2, 2),
            fontSize,
            self.color,
            origin="top-left",
        )
        height = self.textElm.font.get_linesize()
        self.plack = pygame.Surface((length, lines * height + 4))
        self.onEnter = onEnter
        self.focus = False
        self.curser = -1
        self.enterMode = enterMode

    def getLetterEndPos(self, index: int):
        height = self.textElm.font.get_linesize()
        if self.curser < 0:
            return (2, 2, 2, height)
        content = self.textElm.content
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
        size = self.textElm.font.size(lines[lineIndex][: index - sumLength + 1])
        return (2 + size[0], lineIndex * height, 2, height)

    def findLetter(self, pos: Vec):
        x = 2
        y = 2
        for index, char in enumerate(self.textElm.content):
            size = self.textElm.font.size(char)

            if char == "\n":
                y += self.textElm.font.size(char)[1]
            elif isInBox(pos, (x, y, size[0], size[1])):
                return index
            else:
                x += self.textElm.font.size(char)[0]

        return len(self.textElm.content) - 1

    def handleEvents(self, event: pygame.Event, offset: Vec):
        if event.type == pygame.MOUSEBUTTONDOWN:
            rect = self.set_rect_pos(self.plack.get_rect())
            rect.x += offset.x
            rect.y += offset.y
            mouse = pygame.mouse.get_pos()
            if isInBox(mouse, rect):
                self.focus = True
            else:
                self.focus = False
        elif event.type == pygame.TEXTINPUT and self.focus:
            self.textElm.content += event.text
            self.curser += 1
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_BACKSPACE and len(self.textElm.content) > 0:
                self.textElm.content = self.textElm.content[:-1]
                self.curser -= 1
            elif event.key == pygame.K_RETURN and self.focus:
                if self.enterMode:
                    self.onEnter()
                else:
                    self.textElm.content += "\n"
                    self.curser += 1

    def draw(self, surface):
        self.plack.fill(self.bgColor)

        self.textElm.draw(self.plack)
        rect = self.set_rect_pos(self.plack.get_rect())

        if self.focus:
            curserRect = self.getLetterEndPos(self.curser)
            pygame.draw.rect(
                self.plack,
                self.color,
                curserRect,
            )

        surface.blit(self.plack, rect)

    def getText(self):
        return self.textElm.content

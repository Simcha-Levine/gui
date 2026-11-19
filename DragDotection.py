import pygame
from pynput.mouse import Controller


class DragDetection:
    def __init__(self, barHeight) -> None:
        self.dragging = False
        self.startPos = (0, 0)
        self.startWin = (0, 0)
        self.mouse = Controller()
        self.barHeight = barHeight

    def detect(self, event):
        if (
            event.type == pygame.MOUSEBUTTONDOWN
            and event.button == 1
            and pygame.mouse.get_pos()[1] < self.barHeight
        ):
            self.dragging = True
            self.startPos = self.mouse.position
            self.startWin = pygame.display.get_window_position()

        elif (
            event.type == pygame.MOUSEBUTTONUP
            and event.button == 1
            and pygame.mouse.get_pos()[1] < self.barHeight
        ):
            self.dragging = False

        elif event.type == pygame.MOUSEMOTION and self.dragging:
            x, y = self.mouse.position

            pygame.display.set_window_position(
                (
                    self.startWin[0] + x - self.startPos[0],
                    self.startWin[1] + y - self.startPos[1],
                )
            )

from Engine import Engine
from ButtonElm import ButtonElm
from CanvasElm import CanvasElm
from TextField import TextField
from ToggleButton import ToggleButton
from TextElm import TextElm
from Panel import Panel
from Elm import Elm
from EditElm import EditElm
from EditPanel import EditPanel
from EditWindow import EditWindow
from Vec import Vec
from typing import cast
import pygame
import useful
from SimpleEditElm import SimpleEditElm


class Editor:
    def __init__(self) -> None:
        self.engine = Engine(1200, 800, "having fun", fullScreen=False)
        self.root = EditWindow(Vec(100, 100), Vec(500, 400))
        self.selected: EditElm | None = None

        self.engine.addElement(
            "add_button",
            ButtonElm("+ button", Vec(2, 2), Vec(100, 30), 25, onPress=self.addButton),
        )
        self.engine.addElement(
            "add_text",
            ButtonElm("+ text", Vec(2, 34), Vec(100, 30), 25, onPress=self.addText),
        )
        self.engine.addElement(
            "add_canvas",
            ButtonElm("+ canvas", Vec(2, 64), Vec(100, 30), 25, onPress=self.addCanvas),
        )
        self.engine.addElement(
            "add_text_field",
            ButtonElm(
                "+ text field", Vec(2, 94), Vec(100, 30), 25, onPress=self.addTextField
            ),
        )
        self.engine.addElement(
            "add_toggle",
            ButtonElm(
                "+ toggle",
                Vec(2, 124),
                Vec(100, 30),
                25,
                onPress=self.addToggle,
            ),
        )

        self.engine.addElement(
            "add_panel",
            ButtonElm(
                "+ panel",
                Vec(2, 154),
                Vec(100, 30),
                25,
                onPress=self.addPanel,
            ),
        )

        self.engine.addElement(
            "canvas",
            CanvasElm(
                Vec(115, 10),
                Vec(800, 750),
                render=self.render,
                handle_events=self.handle_canvas_events,
            ),
        )

        self.engine.addElement(
            "text_editor",
            TextField(
                Vec(1000, 200),
                500,
                7,
                40,
                (0, 0, 0),
                (255, 255, 255),
                self.engine.bgColor,
                enterMode=False,
            ),
        )

        self.engine.init(update=self.update)

    def getPanel(self):
        if type(self.selected) == EditPanel:
            print("y")
            return self.selected
        return self.root

    def addPanel(self):
        self.getPanel().elements.append(
            EditPanel(
                Vec(10, 10),
                Vec(200, 200),
            )
        )

    def addButton(self):
        self.getPanel().elements.append(
            SimpleEditElm(
                ButtonElm(
                    "button",
                    Vec(10, 10),
                    Vec(100, 30),
                    25,
                ),
            )
        )

    def addCanvas(self):
        self.getPanel().elements.append(
            SimpleEditElm(CanvasElm(Vec(10, 10), Vec(100, 30))),
        )

    def addText(self):
        self.getPanel().elements.append(
            SimpleEditElm(
                TextElm(
                    "hello",
                    Vec(10, 10),
                    30,
                    (0, 0, 0),
                ),
            )
        )

    def addTextField(self):
        self.getPanel().elements.append(
            SimpleEditElm(
                TextField(
                    Vec(10, 10),
                    100,
                    1,
                    30,
                    (0, 0, 0),
                    (255, 255, 255),
                    self.engine.bgColor,
                ),
            )
        )

    def addToggle(self):
        self.getPanel().elements.append(
            SimpleEditElm(ToggleButton("on", True, Vec(10, 10), Vec(35, 35), 25)),
        )

    def update(self, dt):
        pass

    def handle_canvas_events(self, event: pygame.Event, mouse: Vec):
        # for e in reversed(self.elements):
        element = self.root.handleEvent(event, mouse)
        if element:
            if self.selected and self.selected != element:
                self.selected.selected = False
            self.selected = element

    def render(self, surface: pygame.Surface, dt: int):
        surface.fill((100, 100, 100))
        self.root.draw(surface, dt)

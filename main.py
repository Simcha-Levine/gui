import pygame
from TextElm import TextElm
from ButtonElm import ButtonElm
from Vec import Vec
from DragDotection import DragDetection
from Engine import Engine
from TextField import TextField
from CanvasElm import CanvasElm

engine = Engine(800, 600, "having fun")
a = 0
engine.addText(
    "text1",
    TextElm(
        "hello",
        Vec(50, 50),
        40,
        (255, 255, 255),
        bgColor=(255, 0, 0),
        origin="center-center",
    ),
)


def onButtonPress():
    global a
    a += 1


engine.addButton(
    "button1",
    ButtonElm(
        "press me",
        Vec(200, 60),
        Vec(150, 50),
        30,
        color=(0, 0, 0),
        bgColor=(255, 255, 255),
        onPress=onButtonPress,
    ),
)


def onButton2Press():
    global a
    a -= 1


engine.addButton(
    "button2",
    ButtonElm(
        "also me",
        Vec(500, 70),
        Vec(150, 50),
        30,
        color=(0, 0, 0),
        bgColor=(255, 255, 255),
        onPress=onButton2Press,
    ),
)

engine.addText(
    "text2",
    TextElm(
        "",
        Vec(300, 450),
        40,
        (255, 255, 255),
        bgColor=(255, 0, 0),
        origin="center-center",
    ),
)


def onEnter():
    engine.textList["text2"].content = engine.textFieldList["field1"].getText()


engine.addTextField(
    "field1",
    TextField(
        "",
        Vec(160, 380),
        100,
        1,
        30,
        color=(0, 0, 0),
        bgColor=(255, 255, 255),
        onEnter=onEnter,
    ),
)


engine.addTextField(
    "field2",
    TextField(
        "",
        Vec(400, 150),
        300,
        5,
        30,
        color=(0, 0, 0),
        bgColor=(255, 255, 255),
        enterMode=False,
    ),
)


dots = []
dragging = False


def handle_canvas_events(event: pygame.Event, mousePos: Vec):
    global dots, dragging
    if event.type == pygame.MOUSEBUTTONDOWN:
        dragging = True
    elif event.type == pygame.MOUSEBUTTONUP:
        print("d")
        dragging = False
    elif event.type == pygame.MOUSEMOTION and dragging:
        dots.append(mousePos)


def render_to_canvas(surface: pygame.Surface):
    surface.fill((200, 200, 200))
    points = list(map(lambda vec: vec.get(), dots))
    if len(points) > 2:
        pygame.draw.lines(surface, (0, 0, 255), False, points, width=3)


engine.addCanvas(
    "canvas1",
    CanvasElm(
        Vec(450, 300),
        Vec(270, 270),
        render=render_to_canvas,
        handle_events=handle_canvas_events,
    ),
)


def clear_canvas():
    global dots
    dots.clear()


engine.addButton(
    "clear_button",
    ButtonElm(
        "clear",
        Vec(380, 300),
        Vec(50, 20),
        30,
        (0, 0, 0),
        bgColor=(255, 255, 255),
        onPress=clear_canvas,
    ),
)


def update():
    engine.textList["text1"].content = str(a)


def bg_render(surface: pygame.Surface):
    pygame.draw.circle(surface, (255, 255, 0), (200, 120), 200)
    pygame.draw.circle(surface, (0, 255, 255), (700, 300), 200)


def fg_render(surface: pygame.Surface):
    pygame.draw.circle(surface, (255, 0, 255), (200, 200), 50, width=3)
    pygame.draw.circle(surface, (0, 0, 255), (630, 80), 50, width=3)


engine.init(update=update, bg_render=bg_render, fg_render=fg_render)

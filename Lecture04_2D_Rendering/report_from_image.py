from pico2d import *
import math

open_canvas()

character = load_image('character.png')
grass = load_image('grass.png')

def draw_scene(x, y):
    clear_canvas_now()
    grass.draw_now(400, 30)
    character.draw_now(x, y)
    delay(0.01)

def do_rectangle_motion():
    print('Rectangle Motion')

    # bottom line
    for x in range(400, 750 + 1, 10):
        draw_scene(x, 90)

    # right line
    for y in range(90, 550 + 1, 10):
        draw_scene(750, y)

    # top line
    for x in range(750, 50 - 1, -10):
        draw_scene(x, 550)

    # left line
    for y in range(550, 90 - 1, -10):
        draw_scene(50, y)

    # complete the rectangle
    for x in range(50, 400 + 1, 10):
        draw_scene(x, 90)

def do_circle_motion():
    print('Circle Motion')
    cx, cy = 400, 300  # center of circle
    r = 200  # radius
    for deg in range(270, 630, 5):  # 시작을 270도에서 해서 한바퀴 반 돌게 함
        x = cx + r * math.cos(math.radians(deg))
        y = cy + r * math.sin(math.radians(deg))
        draw_scene(x, y)

while True:
    do_rectangle_motion()
    do_circle_motion()
    break

close_canvas()

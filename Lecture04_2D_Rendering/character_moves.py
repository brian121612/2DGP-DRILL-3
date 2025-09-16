from pico2d import *

open_canvas()

boy = load_image('character.png')
grass = load_image('grass.png')

def move_top():
    print('Moving Top')
    for x in range(20,780, 5):
        draw_boy(x, 550)
    pass


def move_right():
    print('Moving Right')
    for y in range(550, 90, -5):
        draw_boy(780, y)
    pass


def move_bottom():
    print('Moving Bottom')
    for x in range(780, 20, -5):
        draw_boy(x, 90)
    pass


def move_left():
    print('Moving Left')
    for y in range(90, 550, 5):
        draw_boy(20, y)
    pass


def move_rectangle():
    print("move rectangle")
    move_top()
    move_right()
    move_bottom()
    move_left()
    pass


def move_circle():
    print("move circle")
    r = 200
    for deg in range(0, 360):
        x = r * math.cos(math.radians(deg)) + 400
        y = r * math.sin(math.radians(deg)) + 300
        draw_boy(x, y)
    pass


def draw_boy(x: float, y: float):
    clear_canvas_now()
    boy.draw_now(x, y)
    grass.draw_now(400, 30)
    delay(0.1)


def move_tri_bottom():
    print('Moving Bottom')
    for x in range (20, 780, 5):
        draw_boy(x, 90)
    pass


def move_tri_up():
    print('Moving Up')
    for i in range (0, 380, 5):
        x = 780 - i
        y = 90 + (460 / 380) * i
        draw_boy(x, y)
    pass


def move_tri_down():
    print('Moving Down')
    for i in range(0, 380, 5):
        x = 400 - i
        y = 550 - (460 / 380) * i
        draw_boy(x, y)
    pass


def move_triangle():
    move_tri_bottom()
    move_tri_up()
    move_tri_down()
    pass


while True:
    # move_rectangle()
    move_triangle()
    # move_circle()
    break
    pass


close_canvas()

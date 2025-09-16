from pico2d import *
import math

open_canvas()

boy = load_image('character.png')
grass = load_image('grass.png')

CHAR_WIDTH = 50   # 캐릭터 이미지의 실제 너비로 수정하세요
CHAR_HEIGHT = 50  # 캐릭터 이미지의 실제 높이로 수정하세요

def draw_scene(x, y):
    clear_canvas_now()
    grass.draw_now(400, 30)
    boy.draw_now(x, y)
    delay(0.01)

def move_rectangle():
    print("move rectangle")
    # 상단
    for x in range(0, 800 - CHAR_WIDTH + 30, 5):
        draw_scene(x, 600 - CHAR_HEIGHT)
    # 우측
    for y in range(600 - CHAR_HEIGHT, 90, -5):
        draw_scene(800 - CHAR_WIDTH + 30, y)
    # 하단
    for x in range(800 - CHAR_WIDTH, 20, -5):
        draw_scene(x, 90)
    # 좌측
    for y in range(90, 600 - CHAR_HEIGHT + 1, 5):
        draw_scene(20, y)

def move_triangle():
    print("move triangle")
    p1 = (400, 600 - CHAR_HEIGHT)
    p2 = (800 - CHAR_WIDTH, 0)
    p3 = (0, 0)
    # p1 -> p2
    for t in range(0, 101, 2):
        x = p1[0] + (p2[0] - p1[0]) * t / 100
        y = p1[1] + (p2[1] - p1[1]) * t / 100
        draw_scene(x, y)
    # p2 -> p3
    for t in range(0, 101, 2):
        x = p2[0] + (p3[0] - p2[0]) * t / 100
        y = p2[1] + (p3[1] - p2[1]) * t / 100
        draw_scene(x, y)
    # p3 -> p1
    for t in range(0, 101, 2):
        x = p3[0] + (p1[0] - p3[0]) * t / 100
        y = p3[1] + (p1[1] - p3[1]) * t / 100
        draw_scene(x, y)

def move_circle():
    print("move circle")
    cx, cy = 400, 300
    r = 250
    for deg in range(0, 360, 5):
        x = cx + r * math.cos(math.radians(deg)) - CHAR_WIDTH // 2
        y = cy + r * math.sin(math.radians(deg)) - CHAR_HEIGHT // 2
        draw_scene(x, y)

while True:
    move_rectangle()
    move_triangle()
    move_circle()
    break

close_canvas()

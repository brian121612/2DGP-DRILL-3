from pico2d import *

# ...existing code...

grass = load_image('grass.png')
rectangle = load_image('rectangle.png')
triangle = load_image('triangle.png')
circle = load_image('circle.png')

# ...existing code...

def move_character():
    # 사각형, 삼각형, 원 순서로 이동
    move_order = ['rectangle', 'triangle', 'circle']
    current_move = 0

    while True:
        clear_canvas()
        grass.draw(400, 30)
        if move_order[current_move] == 'rectangle':
            rectangle.draw(x, y)
            # ...사각형 이동 로직...
        elif move_order[current_move] == 'triangle':
            triangle.draw(x, y)
            # ...삼각형 이동 로직...
        elif move_order[current_move] == 'circle':
            circle.draw(x, y)
            # ...원 이동 로직...

        update_canvas()
        # ...이동 완료 시 current_move += 1, 3이면 break 또는 반복...

# ...existing code...


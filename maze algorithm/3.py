#Eller’s Algorithm
import random

width, height = 20, 10
maze = [['█' for _ in range(width)] for _ in range(height)]
set_row = [i for i in range(width)]

def is_valid(x, y):
    return 0 <= x < width and 0 <= y < height

def connect_cells(x1, y1, x2, y2):
    maze[y1][x1] = '░'
    maze[y2][x2] = '░'

def make_labyrinth():
    for y in range(height):
        for x in range(width - 1):
            if random.random() > 0.5:  # Har bir qatorni tasodifiy bog'lash
                connect_cells(x, y, x + 1, y)

make_labyrinth()

# Labirintni chiqarish
for row in maze:
    print(''.join(row))

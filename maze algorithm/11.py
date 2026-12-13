import random

def generate_maze(width, height):
    maze = [['█' for _ in range(width)] for _ in range(height)]

    def divide(x, y, w, h):
        if w < 2 or h < 2:
            return

        if w > h:
            # Vertikal devor
            wx = x + random.randrange(2, w - 1, 2)
            for i in range(y, y + h):
                maze[i][wx] = '█'
            # Eshikni qoldirish
            wy = y + random.randrange(h)
            maze[wy][wx] = ' '

            divide(x, y, wx - x, h)
            divide(wx + 1, y, x + w - wx - 1, h)
        else:
            # Gorizontal devor
            wy = y + random.randrange(2, h - 1, 2)
            for i in range(x, x + w):
                maze[wy][i] = '█'
            # Eshikni qoldirish
            wx = x + random.randrange(w)
            maze[wy][wx] = ' '

            divide(x, y, w, wy - y)
            divide(x, wy + 1, w, y + h - wy - 1)

    divide(0, 0, width, height)

    maze[1][0] = ' '  # Boshlang'ich nuqta
    maze[height - 2][width - 1] = ' '  # Tugash nuqta

    return maze

def print_maze(maze):
    for row in maze:
        print(''.join(row))

# Labirintni yaratish
width, height = 21, 21
maze = generate_maze(width, height)
print_maze(maze)

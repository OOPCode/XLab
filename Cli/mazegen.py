"""
O'yin uchun maxsus integratsiya qilindi
"""
import random

S, E = 1,2
HORIZONTAL, VERTICAL = 1,2
chozilish1=5
chozilish2=3

def cr_maze(width,height,seed):
    random.seed(seed)
    grid=[[0 for _ in range(width)] for _ in range(height)]
    divide(grid, 0, 0, width, height, choose_orientation(width, height))
    l=8
    sp,gor=" "*l,"▓"*l
    map=(gor * (width*2+1)+' \n')*chozilish2
    for y, row in enumerate(grid):
        submap=''
        submap+='|'
        for x, cell in enumerate(row):
            bottom = y + 1 >= len(grid)
            south = (cell & S != 0 or bottom)
            south2 = (x + 1 < len(grid[y]) and grid[y][x + 1] & S != 0 or bottom)
            east = (cell & E != 0 or x + 1 >= len(grid[y]))

            submap+='_' if south else ' '
            submap+='|' if east else ('_' if south and south2 else ' ')
        submap+='\n'
        #Only Brick -> gor
        submap=submap.replace(' ',sp).replace('|',gor)
        map+=submap.replace('_',sp)*chozilish1
        map+=submap.replace('_',gor)*chozilish2
    return map

def choose_orientation(width, height):
    if width < height:
        return HORIZONTAL
    elif height < width:
        return VERTICAL
    else:
        return random.choice([HORIZONTAL, VERTICAL])

def divide(grid, x, y, width, height, orientation):
    if width < 2 or height < 2:
        return

    horizontal = orientation == HORIZONTAL

    # Where will the wall be drawn from?
    wx = x + (0 if horizontal else random.randint(0, width - 2))
    wy = y + (random.randint(0, height - 2) if horizontal else 0)

    # Where will the passage through the wall exist?
    px = wx + (random.randint(0, width - 1) if horizontal else 0)
    py = wy + (0 if horizontal else random.randint(0, height - 1))

    # What direction will the wall be drawn?
    dx = 1 if horizontal else 0
    dy = 0 if horizontal else 1

    # How long will the wall be?
    length = width if horizontal else height

    # What direction is perpendicular to the wall?
    dir = S if horizontal else E

    for _ in range(length):
        if wx != px or wy != py:
            grid[wy][wx] |= dir
        wx += dx
        wy += dy

    # Recursively divide the remaining areas
    nx, ny = x, y
    w, h = (width, wy - y + 1) if horizontal else (wx - x + 1, height)
    divide(grid, nx, ny, w, h, choose_orientation(w, h))

    nx, ny = (x, wy + 1) if horizontal else (wx + 1, y)
    w, h = (width, y + height - wy - 1) if horizontal else (x + width - wx - 1, height)
    divide(grid, nx, ny, w, h, choose_orientation(w, h))
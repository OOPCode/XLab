#Prim's Algorithm (MST – Minimum Spanning Tree)

import random

# Labirintning o'lchamlari
width, height = 20, 10

# To'liq to'siqlangan xarita yaratish
maze = [['█' for _ in range(width)] for _ in range(height)]

# Bo'sh joylar uchun
directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]  # O'ng, Pastga, Yuqoriga, Chapga

# Kataklar
walls = []

def is_valid(x, y):
    return 0 < x < width - 1 and 0 < y < height - 1

def add_walls(x, y):
    for dx, dy in directions:
        nx, ny = x + dx * 2, y + dy * 2
        if is_valid(nx, ny) and maze[ny][nx] == '█':
            maze[ny][nx] = '░'  # Bu joyni ochiq qilamiz
            maze[y + dy][x + dx] = '░'  # To'siqni olib tashlaymiz
            walls.append((nx, ny))

# Boshlang'ich nuqtani tanlash
start_x, start_y = random.randint(1, (width // 2) - 1) * 2, random.randint(1, (height // 2) - 1) * 2
maze[start_y][start_x] = '░'

# Start nuqtasidan boshlash
add_walls(start_x, start_y)

# Algoritmni ishga tushirish
while walls:
    # Tasodifiy devorni tanlash
    x, y = random.choice(walls)
    walls.remove((x, y))
    
    # Qaysi yo'nalishdagi devorlarni olib tashlash kerakligini tekshirish
    valid_walls = [(x, y) for dx, dy in directions if is_valid(x + dx * 2, y + dy * 2) and maze[y + dy * 2][x + dx * 2] == '█']
    if valid_walls:
        add_walls(x, y)

# Labirintni chiqarish
for row in maze:
    print(''.join(row))

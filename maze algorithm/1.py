#Oddiy Depth-First Search (DFS) asosida 2D labirint generatori
import random

# Labirintning o'lchamlari
width, height = 20, 10

# To'liq to'siqlangan xarita yaratish
maze = [['█' for _ in range(width)] for _ in range(height)]

# Bo'sh joylar (ochiq yo'llar) uchun
directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]  # O'ng, Pastga, Yuqoriga, Chapga

def is_valid(x, y):
    return 0 <= x < width and 0 <= y < height and maze[y][x] == '█'

def dfs(x, y):
    maze[y][x] = '░'  # Bu joyni ochiq qilib qo'yamiz
    
    # Yo'nalishlarni tasodifiy o'zgartirish
    random.shuffle(directions)
    
    for dx, dy in directions:
        nx, ny = x + dx * 2, y + dy * 2
        
        if is_valid(nx, ny):
            maze[y + dy][x + dx] = '░'  # To'siqni olib tashlaymiz
            dfs(nx, ny)

# Boshlang'ich nuqtani tanlash
start_x, start_y = 1, 1
maze[start_y][start_x] = '░'

# DFS yordamida labirintni yaratish
dfs(start_x, start_y)

# Labirintni chiqarish
for row in maze:
    print(''.join(row))

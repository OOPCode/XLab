import mazegen
seed=mazegen.random.randint(0, 0xFFFF_FFFF)
print(seed)
print(mazegen.cr_maze(10,10,seed))
from cs50 import get_int

def print_bricks(bricks):
    for n in range(bricks):
        print("#", end="")

def print_spaces(spaces):
    for i in range(spaces):
        print(" ", end="")

while True:
    height = get_int("Height: ")
    if 1 <= height <= 8:
        break

for n in range(height):
    print_spaces(height - n - 1)
    print_bricks(n + 1)
    print("  ", end="")
    print_bricks(n + 1)
    print()


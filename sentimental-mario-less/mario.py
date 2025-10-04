from cs50 import get_int

def print_row(spaces, bricks):
    for i in range(spaces):
        print(" ", end="")
    for n in range(bricks):
        print("#", end="")
    print()

while True:
    height = get_int("Height: ")
    if 1 <= height <= 8:
        break
for n in range(height):
    print_row(height - n - 1, n + 1)

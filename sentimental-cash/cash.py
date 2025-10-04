from cs50 import get_float

change = get_float("Change: ")
change = round(change * 100)

while change < 0:
    change = get_float("Change: ")
    change = round(change * 100)

quarter = 25
dime = 10
nickel = 5
penny = 1
coins = 0

while change >= quarter:
    change -= quarter
    coins += 1

while change >= dime:
    change -= dime
    coins += 1

while change >= nickel:
    change -= nickel
    coins += 1

while change >= penny:
    change -= penny
    coins += 1

print(f"{coins}")


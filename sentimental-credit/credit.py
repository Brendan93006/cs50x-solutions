from cs50 import get_int

number = get_int("Number: ")
length = len(str(abs(number)))
digits = str(number)
digit_1 = int(digits[0])
digit_2 = int(digits[1])

def luhns_algorithm(digits):
    total = 0
    for i in range(len(digits) - 2, -1, -2):
        digit = int(digits[i])
        digit *= 2
        if digit > 9:
            digit = digit - 9
        total += digit

    for i in range(len(digits) - 1, -1, -2):
        digit = int(digits[i])
        total += digit

    if total % 10 == 0:
        return True
    else:
        return False

if luhns_algorithm(digits):
    if digit_1 == 3 and (digit_2 == 4 or digit_2 == 7) and length == 15:
        print("AMEX")
    elif digit_1 == 5 and (digit_2 == 1 or digit_2 == 2 or digit_2 == 3 or digit_2 == 4 or digit_2 == 5) and length == 16:
        print("MASTERCARD")
    elif digit_1 == 4 and (length == 13 or length == 16):
        print("VISA")
    else:
        print("INVALID")
else:
    print("INVALID")

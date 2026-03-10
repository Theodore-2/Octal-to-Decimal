def octal_to_decimal(octal_str):
    decimal = 0
    power = 0

    for digit in reversed(octal_str):

        if digit not in "01234567":
            raise ValueError("Invalid octal number. Only digits 0-7 are allowed.")

        decimal += int(digit) * (8 ** power)
        power += 1

    return decimal


octal_input = input("Enter an octal number: ")

try:
    result = octal_to_decimal(octal_input)
    print("Decimal equivalent:", result)
except ValueError as e:
    print(e)
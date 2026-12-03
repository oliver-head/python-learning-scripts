def check_card(number):
    number = number.replace(" ", "").replace("-", "")

    if not number.isascii() or not number.isdigit() or not 12 <= len(number) <= 19:
        return False

    total = 0
    for position, digit in enumerate(reversed(number)):
        value = int(digit)
        if position % 2 == 1:
            value *= 2
            if value > 9:
                value -= 9
        total += value

    return total % 10 == 0 and any(digit != "0" for digit in number)


if __name__ == "__main__":
    card_number = input("Enter a card number: ")
    if check_card(card_number):
        print("The number passes the checksum.")
    else:
        print("The number is invalid.")
    print("This cannot confirm whether a card or CVV is real or active.")

print("Simple calculator")
print("Choose +, -, *, or /")

try:
    first = float(input("First number: "))
    operator = input("Operator: ").strip()
    second = float(input("Second number: "))

    if operator == "+":
        print("Answer:", first + second)
    elif operator == "-":
        print("Answer:", first - second)
    elif operator == "*":
        print("Answer:", first * second)
    elif operator == "/":
        if second == 0:
            print("You can't divide by zero.")
        else:
            print("Answer:", first / second)
    else:
        print("Unknown operator.")
except ValueError:
    print("Please enter valid numbers.")

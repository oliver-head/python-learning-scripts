print("Temperature converter")
print("1. Celsius to Fahrenheit")
print("2. Fahrenheit to Celsius")

choice = input("Choose 1 or 2: ").strip()

if choice == "1" or choice == "2":
    try:
        temperature = float(input("Enter the temperature: "))
        if choice == "1":
            result = temperature * 9 / 5 + 32
            print("Fahrenheit:", round(result, 2))
        else:
            result = (temperature - 32) * 5 / 9
            print("Celsius:", round(result, 2))
    except ValueError:
        print("Please enter a valid number.")
else:
    print("Please choose 1 or 2.")

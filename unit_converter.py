
def km_to_miles(km):
    return km * 0.621371


def miles_to_km(miles):
    return miles / 0.621371


def celsius_to_fahrenheit(celsius):
    return (celsius * 9/5) + 32


def fahrenheit_to_celsius(fahrenheit):
    return (fahrenheit - 32) * 5/9


def kg_to_pounds(kg):
    return kg * 2.20462


def pounds_to_kg(pounds):
    return pounds / 2.20462


while True:
    print("\n===== UNIT CONVERTER =====")
    print("1. Kilometers to Miles")
    print("2. Miles to Kilometers")
    print("3. Celsius to Fahrenheit")
    print("4. Fahrenheit to Celsius")
    print("5. Kilograms to Pounds")
    print("6. Pounds to Kilograms")
    print("7. Exit")

    choice = input("\nEnter your choice: ").strip()

    if choice == "7":
        print("Thank you for using Unit Converter!")
        break

    conversions = {
        "1": ("Enter kilometers: ", km_to_miles, "miles"),
        "2": ("Enter miles: ", miles_to_km, "km"),
        "3": ("Enter Celsius: ", celsius_to_fahrenheit, "°F"),
        "4": ("Enter Fahrenheit: ", fahrenheit_to_celsius, "°C"),
        "5": ("Enter kilograms: ", kg_to_pounds, "pounds"),
        "6": ("Enter pounds: ", pounds_to_kg, "kg")
    }

    if choice not in conversions:
        print("Invalid choice! Please select 1 to 7.")
        continue

    prompt, function, unit = conversions[choice]

    try:
        value = input(prompt).strip()

        if value == "":
            print("Input cannot be empty!")
            continue

        number = float(value)
        result = function(number)

        print(f"Converted value: {result:.2f} {unit}")

    except ValueError:
        print("Invalid input! Please enter a valid number.")

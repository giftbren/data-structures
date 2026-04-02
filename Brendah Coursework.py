from datetime import datetime
def get_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Invalid input. Please enter an integer.")

def get_float(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a number.")

# ===========================
# Calculation Modules
# ===========================
def circle_area():
    PI = 3.14159
    radius = get_float("Enter radius: ")
    print(f"Area of circle: {PI * (radius ** 2):.2f}")

def temp_conversion():
    celsius = get_float("Enter temperature in Celsius: ")
    fahrenheit = (celsius * 9/5) + 32
    print(f"{celsius}°C is {fahrenheit}°F")

def even_odd():
    num = get_int("Enter a number: ")
    print(f"{num} is {'even' if num % 2 == 0 else 'odd'}")

def tip_calculator():
    bill = get_float("Enter bill amount: ")
    tip = get_float("Enter tip percentage: ")
    total = bill + (bill * tip / 100)
    print(f"Total amount with tip: {total:.2f}")

def age_calculator():
    birth_year = get_int("Enter your birth year: ")
    current_year = datetime.now().year
    print(f"You are {current_year - birth_year} years old.")

def palindrome_check():
    user_string = input("Enter a string: ").strip().lower()
    if user_string == user_string[::-1]:
        print("It's a palindrome!")
    else:
        print("Not a palindrome.")

def string_ops():
    text = input("Enter text for operations: ")
    print(f"Reversed: {text[::-1]}")
    print(f"Uppercase: {text.upper()}")
    print(f"Lowercase: {text.lower()}")
    print(f"Underscored: {text.replace(' ', '_')}")

# ===========================
# Main Menu System
# ===========================
def main_menu():
    # Map numbers to functions
    menu_options = {
        "1": ("Circle Area", circle_area),
        "2": ("Celsius to Fahrenheit", temp_conversion),
        "3": ("Even or Odd Check", even_odd),
        "4": ("Tip Calculator", tip_calculator),
        "5": ("Age Calculator", age_calculator),
        "6": ("Palindrome Checker", palindrome_check),
        "7": ("General String Operations", string_ops),
        "0": ("Exit", None)
    }

    while True:
        print("\n--- PYTHON UTILITY MENU ---")
        for key, value in menu_options.items():
            print(f"[{key}] {value[0]}")
        
        choice = input("\nSelect an option: ").strip()

        if choice == "0":
            print("Goodbye!")
            break
        elif choice in menu_options:
            print(f"\n--- {menu_options[choice][0]} ---")
            menu_options[choice][1]()
        else:
            print("Invalid selection. Try again.")

if __name__ == "__main__":
    main_menu()
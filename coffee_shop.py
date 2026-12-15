
# Campus Coffee Shop Ordering System
# CSC-154 Semester Project
# Seth Wetherington

# Starting drink menu
menu = {
    "Coffee": 2.50,
    "Latte": 4.00,
    "Cappuccino": 3.75,
    "Hot Chocolate": 3.00,
    "Tea": 2.00
}

# Store customer orders
orders = []

# Display available drinks
def display_menu():
    print("\n===== DRINK MENU =====")

    for number, (drink, price) in enumerate(menu.items(), 1):
        print(f"{number}. {drink} - ${price:.2f}")


# Main program
def main():
    while True:
        print("\n================================")
        print("   CAMPUS COFFEE SHOP SYSTEM")
        print("================================")
        print("1. Customer")
        print("2. Barista")
        print("3. Manager")
        print("4. Exit")

        choice = input("Select your role: ")

        if choice == "1":
            display_menu()

        elif choice == "2":
            print("\nBarista features coming soon.")

        elif choice == "3":
            print("\nManager features coming soon.")

        elif choice == "4":
            print("\nThank you for using the Coffee Shop System!")
            break

        else:
            print("\nInvalid selection. Please try again.")


if __name__ == "__main__":
    main()

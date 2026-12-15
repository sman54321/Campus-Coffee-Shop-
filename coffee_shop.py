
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


# Place a customer order
def place_order():
    if not menu:
        print("\nNo drinks are currently available.")
        return

    while True:
        display_menu()
        print("0. Cancel order")

        choice = input("Select a drink: ")

        if choice == "0":
            return

        if not choice.isdigit():
            print("Invalid selection. Please try again.")
            continue

        choice = int(choice)
        drinks = list(menu.keys())

        if choice < 1 or choice > len(drinks):
            print("Invalid selection. Please try again.")
            continue

        drink = drinks[choice - 1]
        price = menu[drink]

        print(f"\nSelected drink: {drink}")
        print(f"Total: ${price:.2f}")

        while True:
            confirm = input("Confirm order (y/n): ").lower()

            if confirm == "y":
                order_number = len(orders) + 1

                order = {
                    "number": order_number,
                    "drink": drink,
                    "price": price,
                    "status": "Pending"
                }

                orders.append(order)

                print("\nOrder placed successfully!")
                print(f"Order number: {order_number}")
                print(f"Drink: {drink}")
                print("Status: Pending")
                return

            elif confirm == "n":
                print("Order cancelled.")
                return

            else:
                print("Please enter y or n.")


# Customer menu
def customer_menu():
    while True:
        print("\n===== CUSTOMER MENU =====")
        print("1. View drinks")
        print("2. Place an order")
        print("3. Return to main menu")

        choice = input("Select an option: ")

        if choice == "1":
            display_menu()

        elif choice == "2":
            place_order()

        elif choice == "3":
            break

        else:
            print("Invalid selection. Please try again.")


# Display pending orders
def view_pending_orders():
    print("\n===== PENDING ORDERS =====")

    found = False

    for order in orders:
        if order["status"] == "Pending":
            print(f"Order #{order['number']} - {order['drink']}")
            found = True

    if not found:
        print("There are no pending orders.")

    return found


# Mark an order as Done
def complete_order():
    if not view_pending_orders():
        return

    choice = input("\nEnter the order number to complete: ")

    if not choice.isdigit():
        print("Invalid order number.")
        return

    order_number = int(choice)

    for order in orders:
        if order["number"] == order_number:
            if order["status"] == "Pending":
                order["status"] = "Done"
                print(f"Order #{order_number} marked as Done.")
                return
            else:
                print("This order has already been completed.")
                return

    print("Order number not found.")


# Barista menu
def barista_menu():
    while True:
        print("\n===== BARISTA MENU =====")
        print("1. View pending orders")
        print("2. Complete an order")
        print("3. Return to main menu")

        choice = input("Select an option: ")

        if choice == "1":
            view_pending_orders()

        elif choice == "2":
            complete_order()

        elif choice == "3":
            break

        else:
            print("Invalid selection. Please try again.")



# Get a valid drink price
def get_price():
    while True:
        try:
            price = float(input("Enter drink price: $"))

            if 0 < price < float("inf"):
                return round(price, 2)

            print("Price must be a positive, finite number.")

        except ValueError:
            print("Invalid price. Please enter a number.")


# Add a new drink
def add_drink():
    name = input("Enter the new drink name: ").strip()

    if not name:
        print("Drink name cannot be empty.")
        return

    for drink in menu:
        if drink.lower() == name.lower():
            print("This drink already exists.")
            return

    price = get_price()
    menu[name] = price

    print(f"{name} added successfully!")


# Remove an existing drink
def remove_drink():
    if not menu:
        print("The menu is empty.")
        return

    display_menu()
    choice = input("Select a drink to remove: ")

    if not choice.isdigit():
        print("Invalid selection.")
        return

    choice = int(choice)
    drinks = list(menu.keys())

    if choice < 1 or choice > len(drinks):
        print("Invalid selection.")
        return

    drink = drinks[choice - 1]
    del menu[drink]

    print(f"{drink} removed successfully!")


# Update a drink price
def update_price():
    if not menu:
        print("The menu is empty.")
        return

    display_menu()
    choice = input("Select a drink to update: ")

    if not choice.isdigit():
        print("Invalid selection.")
        return

    choice = int(choice)
    drinks = list(menu.keys())

    if choice < 1 or choice > len(drinks):
        print("Invalid selection.")
        return

    drink = drinks[choice - 1]
    new_price = get_price()

    menu[drink] = new_price

    print(f"{drink} price updated to ${new_price:.2f}.")


# Manager menu
def manager_menu():
    while True:
        print("\n===== MANAGER MENU =====")
        print("1. View drinks")
        print("2. Add a drink")
        print("3. Remove a drink")
        print("4. Update a drink price")
        print("5. Return to main menu")

        choice = input("Select an option: ")

        if choice == "1":
            display_menu()

        elif choice == "2":
            add_drink()

        elif choice == "3":
            remove_drink()

        elif choice == "4":
            update_price()

        elif choice == "5":
            break

        else:
            print("Invalid selection. Please try again.")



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
            customer_menu()

        elif choice == "2":
            barista_menu()

        elif choice == "3":
            manager_menu()

        elif choice == "4":
            print("\nThank you for using the Coffee Shop System!")
            break

        else:
            print("\nInvalid selection. Please try again.")


if __name__ == "__main__":
    main()

            print("\nInvalid selection. Please try again.")


if __name__ == "__main__":
    main()

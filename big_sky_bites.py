import csv

inventory = {}
sales = []

# Checks that the price is between one cent and the menu price limit.
def valid_price(price_text):
    """Checks that the price is between one cent and the menu price limit."""
    
    if price_text.replace(".", "", 1).isdecimal():
        price_parts = price_text.split(".")

        if len(price_parts) == 2 and len(price_parts[1]) > 2:
            return False

        return 0.01 <= float(price_text) <= 100

    return False


# Checks that a quantity is a whole number from 0 to 1,000.
def valid_quantity(quantity_text):
    """Checks that a quantity is a whole number from 0 to 1,000."""

    if len(quantity_text) <= 4 and quantity_text.isdecimal():
        return int(quantity_text) <= 1000

    return False


# Loads food items from the inventory CSV file
def load_inventory():
    """Reads inventory.csv and loads the data into the inventory dictionary"""

    with open("inventory.csv", "r") as file:
        reader = csv.reader(file)
        next(reader)

        for row in reader:
            if len(row) == 3:
                item = row[0]
                price = float(row[1])
                quantity = int(row[2])

                inventory[item] = {
                    "price": price,
                    "quantity": quantity
                }


# Loads previous sales transactions from the CSV file
def load_sales():
    """Reads sales.csv and loads previous transactions into the sales list."""

    with open("sales.csv", "r") as file:
        reader = csv.reader(file)
        next(reader)

        for row in reader:
            if len(row) == 4 or len(row) == 5:
                sale_date = ""

                if len(row) == 5:
                    sale_date = row[4]

                sale = {
                    "item": row[0],
                    "quantity": int(row[1]),
                    "price": float(row[2]),
                    "total": float(row[3]),
                    "date": sale_date
                }

                sales.append(sale)


# Saves sales transactions to the CSV file
def save_sales():
    """Writes the sales list to sales.csv."""

    with open("sales.csv", "w") as file:
        writer = csv.writer(file)

        writer.writerow(["item", "quantity", "price", "total", "date"])

        for sale in sales:
            writer.writerow([
                sale["item"],
                sale["quantity"],
                sale["price"],
                sale["total"],
                sale["date"]
            ])


# Records a customer sale and updates inventory
def record_sale():
    """Records a sale and reduces the available inventory"""

    # Ask which food item was sold
    while True:
        item = input("Enter food item name (or B to cancel): ").strip()

        if item.lower() == "b":
            print("Sale canceled.")
            return

        existing_item = ""

        for name in inventory:
            if name.lower() == item.lower():
                existing_item = name
                break

        if existing_item != "":
            break

        else:
            print("Item not found. Please try again.")

    # Ask how many items were sold
    while True:
        quantity_input = input(
            f"How many of '{existing_item}' did you sell? "
            "(Enter quantity sold or B to cancel): "
        ).strip()

        if quantity_input.lower() == "b":
            print("Sale canceled.")
            return

        elif valid_quantity(quantity_input):
            quantity = int(quantity_input)

            if quantity <= 0:
                print("Quantity must be greater than zero.")

            elif quantity > inventory[existing_item]["quantity"]:
                print("Not enough inventory available. Please try again.")

            else:
                break

        else:
            print("Invalid quantity. Please try again.")

    # Ask for the sale date until it matches YYYY-MM-DD or the user cancels.
    while True:
        sale_date = input("Enter sale date (YYYY-MM-DD or B to cancel): ").strip()

        if sale_date.lower() == "b":
            print("Sale canceled.")
            return

        date_parts = sale_date.split("-")

        if len(date_parts) == 3:
            year, month, day = date_parts

            if len(year) == 4 and len(month) == 2 and len(day) == 2:
                if year.isdecimal() and month.isdecimal() and day.isdecimal():
                    break

        print("Invalid date format. Please enter a date like 2026-12-02.")

    # Calculate the sale
    price = inventory[existing_item]["price"]
    total = price * quantity

    # Create a transaction dictionary
    sale = {
        "item": existing_item,
        "quantity": quantity,
        "price": price,
        "total": total,
        "date": sale_date
    }
    
    # Add the transaction to the sales list
    sales.append(sale)

    # Reduce the available inventory
    inventory[existing_item]["quantity"] -= quantity

    # Display the sale information
    print("\n=== Sale Recorded ===")
    print(f"Item: {existing_item}")
    print(f"Quantity: {quantity}")
    print(f"Total: ${total:.2f}")
    print(f"Remaining inventory: {inventory[existing_item]['quantity']}\n")
    input("Press 'Enter' to return to the main menu...")


# Saves the current inventory to the CSV file
def save_inventory():
    """Writes the inventory dictionary to inventory.csv"""

    with open("inventory.csv", "w") as file:
        writer = csv.writer(file)

        writer.writerow(["item", "price", "quantity"])

        for item, details in inventory.items():
            writer.writerow([item, details["price"], details["quantity"]])


# Displays all food items and their inventory details
def view_inventory():
    """Displays all food items and their inventory details"""

    print("\n=== Big Sky Bites Inventory ===\n")

    for item, details in inventory.items():
        print(f"{item}: ${details['price']:.2f}, Quantity: {details['quantity']}")

    input("\nPress 'Enter' to return to the main menu...")


# Allows the user to add or update food items
def update_inventory():
    """Allows the user to add or update food items"""

    while True:
        item = input("Enter food item name (or B to go back): ").strip()

        if item.lower() == "b":
            return

        existing_item = ""

        for name in inventory:
            if name.lower() == item.lower():
                existing_item = name
                break

        if existing_item != "" or item.replace(" ", "").isalpha():
            break

        print("Invalid food item name. Use letters and spaces only.")

    if existing_item != "":
        print(f"{existing_item} already exists in inventory.")

        print("1. Change Price")
        print("2. Change Quantity")

        choice = input("Enter 1 or 2 (or B to cancel): ").strip().lower()

        while choice != "1" and choice != "2" and choice != "b":
            print("Invalid option. Please enter 1, 2, or B.")
            choice = input("Enter 1 or 2 (or B to cancel): ").strip().lower()

        if choice == "b":
            print("Update canceled.")
            return

        if choice == "1":

            while True:
                new_price = input("Enter new price (or B to cancel): ").strip()

                if new_price.lower() == "b":
                    print("Update canceled.")
                    return

                elif valid_price(new_price):
                    inventory[existing_item]["price"] = float(new_price)
                    print("Price updated successfully!")
                    break

                else:
                    print("Enter a price from $0.01 to $100.00, using up to two decimal places.")

        elif choice == "2":

            while True:
                new_quantity = input("Enter new quantity (or B to cancel): ").strip()

                if new_quantity.lower() == "b":
                    print("Update canceled.")
                    return

                elif valid_quantity(new_quantity):
                    inventory[existing_item]["quantity"] = int(new_quantity)
                    print("Quantity updated successfully!")
                    break

                else:
                    print("Enter a whole number from 0 to 1,000.")

    else:
        item = item.title()
        
        while True:
            add_item = input(
                f"{item} is not currently in inventory. "
                "Do you want to add this item? (Y/N): "
            ).strip().lower()

            if add_item == "y":
                break

            if add_item == "n":
                print("Item addition canceled.")
                return

            print("Invalid option. Please enter Y or N.")

        # Get the price
        while True:
            new_price = input("Enter price (or B to cancel): ").strip()

            if new_price.lower() == "b":
                print("Item addition canceled.")
                return

            elif valid_price(new_price):
                break

            else:
                print("Enter a price from $0.01 to $100.00, using up to two decimal places.")

        # Get the quantity
        while True:
            new_quantity = input("Enter quantity (or B to cancel): ").strip()

            if new_quantity.lower() == "b":
                print("Item addition canceled.")
                return

            elif valid_quantity(new_quantity):
                break

            else:
                print("Enter a whole number from 0 to 1,000.")

        # Confirm the new item
        print(f"\nItem: {item}")
        print(f"Price: ${float(new_price):.2f}")
        print(f"Quantity: {new_quantity}")

        while True:
            confirm = input("Save this item? (Y/N): ").lower().strip()

            if confirm == "y":
                inventory[item] = {
                    "price": float(new_price),
                    "quantity": int(new_quantity)
                }

                print(f"{item} added successfully!")
                break

            elif confirm == "n" or confirm == "b":
                print("Item addition canceled.")
                break

            else:
                print("Invalid option. Please enter Y or N.")


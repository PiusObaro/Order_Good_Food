from datetime import datetime
import uuid
from decimal import Decimal


# Function to view all saved receipts
def view_receipts():
    try:
        with open("receipts.txt", "r", encoding="utf-8") as file:
            saved_receipts = file.read()

            if saved_receipts:
                print("====== ALL SAVED RECEIPTS ======")
                print(saved_receipts)
            else:
                print("No receipts have been saved yet!")

    except FileNotFoundError:
        print("No receipt file found!")


menu = {
    1: {"name": "Jollof Rice", "price": 3000},
    2: {"name": "Amala", "price": 4000},
    3: {"name": "Beans", "price": 2500},
    4: {"name": "Yam", "price": 3000},
    5: {"name": "Corn", "price": 2000},
}

# Function to calculate food subtotal
def calculate_subtotal(price, quantity):
    subtotal = price * quantity
    return subtotal


# Function to calculate the grand total
def calculate_grand_total(order):
    grand_total = 0

    for item in order:
        grand_total += item["subtotal"]

    return grand_total

# Function to display the menu
def display_menu(menu):
    print("====== OUR FOOD MENU ======")

    for key, item in menu.items():
        print(key, item["name"], "- ₦", item["price"])


# Function to display the order
def display_order(order):

    

    print("====== REVIEW YOUR ORDER ======")

    for index, item in enumerate(order, start=1):
        print(index, item["name"], "x", item["quantity"], "- ₦", item["subtotal"])

# Function to display order summary
def display_summary(order):
    print("====== YOUR ORDER SUMMARY ======")

    grand_total = calculate_grand_total(order)

    for item in order:
        print("Food:", item["name"])
        print("Price: ₦", item["price"])
        print("Quantity:", item["quantity"])
        print("Subtotal: ₦", item["subtotal"])
        print("-------------------------")

    print("Grand Total: ₦", grand_total)

    return grand_total


# Function to collect customer payment

# Function to collect customer payment

def collect_payment(grand_total):
    payment = Decimal("0.00")

    while payment < grand_total:
        try:
            amount = Decimal(input("Enter payment: ₦ "))

            if amount <= 0:
                print("Payment must be greater than zero!")
                continue

            payment += amount

            if payment < grand_total:
                balance = grand_total - payment

                print("Insufficient payment!")
                print(f"Amount received: ₦ {payment:.2f}")
                print(f"Remaining balance: ₦ {balance:.2f}")

        except ValueError:
            print("Please enter numbers only!")

    change = payment - Decimal(str(grand_total))

    print(f"Amount paid: ₦ {payment:.2f}")
    print(f"Your change: ₦ {change:.2f}")
    print("Thank you for ordering with us!")

    return payment



def welcome():

    print("=============================")
    print("  WELCOME TO ORDER GOOD FOODS")
    print("=============================")


while True:
    customer_name = input("Enter your name: ").strip()

    if customer_name:
        break

    print("Customer name cannot be empty!")

welcome()

display_menu(menu)



order = []

while True:
    choice = input("Enter food number or type done: ")

    if choice.lower() == "done":
        break

    try:
        choice = int(choice)
    except ValueError:
        print("Please enter a valid food number!")
        continue

    if choice not in menu:
        print("Invalid food selection!")
        continue

    selected_food = menu[choice]

    print("You selected:", selected_food["name"])
    print("Price: ₦", selected_food["price"])

    # Quantity validation
    while True:
        try:
            quantity = int(input("Enter quantity: "))

            if quantity <= 0:
                print("Quantity must be greater than zero!")
                continue

            if quantity > 20:
                print("You cannot order more than 20 of one food item!")
                continue

            break

        except ValueError:
            print("Invalid input! Please enter numbers only.")

    # Calculate subtotal
    total_price = calculate_subtotal(selected_food["price"], quantity)

    # Add food to order
    order.append({
        "name": selected_food["name"],
        "price": selected_food["price"],
        "quantity": quantity,
        "subtotal": total_price
    })

    print("Food added successfully!")

    # Ask whether customer wants another food
    while True:
        continue_ordering = input("Do you want to order another food? (yes/no): ")

        if continue_ordering.lower() in ["yes", "y"]:
            break

        elif continue_ordering.lower() in ["no", "n", "checkout"]:
            break

        else:
            print("Please enter yes or no!")

    if continue_ordering.lower() in ["no", "n", "checkout"]:
        break


# Check whether order is empty
if len(order) == 0:
    print("You have not ordered any food!")
    print("Thank you for visiting!")
    exit()



# Review order

while True:
    display_order(order)

    change_choice = input("Do you want to change your order? (yes/no): ")

    if change_choice.lower() in ["no", "n"]:
        break

    elif change_choice.lower() in ["yes", "y"]:
        try:
            item_number = int(input("Enter item number to change: "))

            if 1 <= item_number <= len(order):
                selected_item = order[item_number - 1]

                print("1. Increase quantity")
                print("2. Reduce quantity")
                print("3. Remove entire food item")

                action = input("Choose an option: ")

                if action == "1":

                    while True:
                        try:
                            new_quantity = int(input("Enter new quantity: "))

                            if new_quantity <= selected_item["quantity"]:
                                print("New quantity must be greater than current quantity!")
                                continue

                            if new_quantity > 20:
                                print("You cannot order more than 20 of one food item!")
                                continue

                            selected_item["quantity"] = new_quantity

                            selected_item["subtotal"] = calculate_subtotal(
                                selected_item["price"], new_quantity
                            )

                            print("Quantity increased successfully!")
                            break

                        except ValueError:
                            print("Please enter numbers only!")

                elif action == "2":

                    while True:
                        try:
                            new_quantity = int(input("Enter new quantity: "))

                            if new_quantity <= 0:
                                print("Quantity must be greater than zero!")
                                continue

                            if new_quantity >= selected_item["quantity"]:
                                print("New quantity must be smaller than current quantity!")
                                continue

                            selected_item["quantity"] = new_quantity

                            selected_item["subtotal"] = calculate_subtotal(
                                selected_item["price"], new_quantity
                            )

                            print("Quantity reduced successfully!")
                            break

                        except ValueError:
                            print("Please enter numbers only!")

                elif action == "3":
                    removed_item = order.pop(item_number - 1)
                    print(removed_item["name"], "removed successfully!")

                else:
                    print("Invalid option!")

            else:
                print("Invalid item number!")

        except ValueError:
            print("Please enter valid numbers!")

    else:
        print("Please enter yes or no!")

    if len(order) == 0:
        print("Your order is empty!")
        print("Please place an order again.")
        exit()





# Display order summary
grand_total = display_summary(order)

# Payment section
payment = collect_payment(grand_total)


# Function to print customer receipt

def print_receipt(customer_name, order, grand_total, payment):
    now = datetime.now()

    transaction_id = uuid.uuid4().hex[:10].upper()

    receipt = ""

    receipt += "==============================\n"
    receipt += "       ORDER GOOD FOODS\n"
    receipt += "        CUSTOMER RECEIPT\n"
    receipt += "==============================\n"

    receipt += f"Customer: {customer_name}\n"
    receipt += f"Transaction ID: OF-{transaction_id}\n"
    receipt += f"Date: {now.strftime('%d-%m-%Y')}\n"
    receipt += f"Time: {now.strftime('%I:%M %p')}\n"
    receipt += "------------------------------\n"

    for item in order:
        receipt += f"Food: {item['name']}\n"
        receipt += f"Quantity: {item['quantity']}\n"
        receipt += f"Unit Price: ₦ {item['price']}\n"
        receipt += f"Subtotal: ₦ {item['subtotal']}\n"
        receipt += "------------------------------\n"

    receipt += f"GRAND TOTAL: ₦ {grand_total}\n"
    receipt += f"AMOUNT PAID: ₦ {payment:.2f}\n"
    receipt += f"CHANGE: ₦ {payment - grand_total:.2f}\n"
    receipt += "==============================\n"
    receipt += "Thank you for ordering with us!\n"
    receipt += "       Visit us again!\n"
    receipt += "==============================\n"

    print(receipt)

    with open("receipts.txt", "a", encoding="utf-8") as file:
        file.write(receipt + "\n")

    print("Receipt saved successfully!")

# Print customer receipt
print_receipt(customer_name, order, grand_total, payment)

# Ask whether to view saved receipts
view_choice = input("Do you want to view all saved receipts? (yes/no): ")

if view_choice.lower() in ["yes", "y"]:
    view_receipts()
else:
    print("Thank you!")
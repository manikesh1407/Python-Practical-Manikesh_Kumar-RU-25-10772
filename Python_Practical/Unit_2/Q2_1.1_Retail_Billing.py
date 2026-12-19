
# Name: Manikesh Kumar
# Roll No: RU-25-10772
# Unit: 2
# Question: 2.1

import math
import datetime
import billing_utils

cart = []

while True:
    print("\n===== RETAIL BILLING SYSTEM =====")
    print("1. Display Inventory")
    print("2. Add Product to Cart")
    print("3. Generate Invoice")
    print("4. Exit")

    try:
        choice = int(input("Enter your choice: "))
    except ValueError:
        print("Please enter a valid choice!")
        continue

    if choice == 1:
        billing_utils.display_inventory()

    elif choice == 2:
        billing_utils.display_inventory()

        code = input("\nEnter product code: ").upper()

        try:
            quantity = int(input("Enter quantity: "))
            billing_utils.add_to_cart(cart, code, quantity)
        except ValueError:
            print("Invalid quantity!")

    elif choice == 3:
        if len(cart) == 0:
            print("Your cart is empty!")
        else:
            billing_utils.generate_invoice(cart)
            cart.clear()

    elif choice == 4:
        print("Thank you for shopping!")
        break

    else:
        print("Invalid choice! Try again.")


# Name: Manikesh Kumar
# Roll No: RU-25-10772
# Unit: 2
# Question: 2.1

from datetime import datetime

# Store inventory using nested dictionary
inventory = {
    "P101": {"name": "Rice", "price": 60, "stock": 20, "category": "Grocery"},
    "P102": {"name": "Milk", "price": 30, "stock": 30, "category": "Dairy"},
    "P103": {"name": "Bread", "price": 40, "stock": 25, "category": "Bakery"},
    "P104": {"name": "Paneer", "price": 100, "stock": 15, "category": "Dairy"},
    "P105": {"name": "Sugar", "price": 45, "stock": 20, "category": "Grocery"}
}

# Promotional categories
promo_categories = {"Dairy", "Bakery"}

def display_inventory():
    print("\n===== STORE INVENTORY =====")
    for code, item in inventory.items():
        print(code, item)

def add_to_cart(cart, code, quantity):
    if code not in inventory:
        print("Invalid product code!")
        return

    if quantity <= 0:
        print("Quantity must be positive!")
        return

    if inventory[code]["stock"] < quantity:
        print("Insufficient stock!")
        return

    cart.append((code, quantity))
    inventory[code]["stock"] -= quantity
    print("Product added successfully!")

def generate_invoice(cart):
    subtotal = 0
    purchased_categories = set()

    print("\n========== INVOICE ==========")
    print("Date:", datetime.now().strftime("%d-%m-%Y %H:%M:%S"))

    print("\nProduct       Qty    Price    Total")

    for code, quantity in cart:
        item = inventory[code]
        total = item["price"] * quantity
        subtotal += total
        purchased_categories.add(item["category"])

        print(item["name"], quantity, item["price"], total)

    # Set operations
    common = purchased_categories.intersection(promo_categories)
    other = purchased_categories.difference(promo_categories)

    print("\nSubtotal:", subtotal)

    # Tiered discount
    if subtotal >= 1000:
        discount_rate = 0.15
    elif subtotal >= 500:
        discount_rate = 0.10
    elif subtotal >= 200:
        discount_rate = 0.05
    else:
        discount_rate = 0

    discount = subtotal * discount_rate
    taxable_amount = subtotal - discount

    # GST calculation
    gst = taxable_amount * 0.05
    grand_total = taxable_amount + gst

    print("Discount:", discount)
    print("GST (5%):", gst)
    print("Grand Total:", round(grand_total, 2))

    print("\nPurchased Categories:", purchased_categories)
    print("Promotional Categories:", promo_categories)
    print("Eligible Categories:", common)
    print("Other Categories:", other)

    print("=============================")

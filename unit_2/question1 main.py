# Name: Tamanna Sindhu
# Roll No: 11513
# Unit: 3
# Question No: 3

import math
import datetime

import billing_utils

# Store inventory
inventory = {
    "P101": {
        "name": "Notebook",
        "price": 50,
        "stock": 20,
        "category": "Stationery"
    },

    "P102": {
        "name": "Pen",
        "price": 20,
        "stock": 30,
        "category": "Stationery"
    },

    "P103": {
        "name": "Bag",
        "price": 600,
        "stock": 10,
        "category": "Accessories"
    },

    "P104": {
        "name": "Bottle",
        "price": 150,
        "stock": 15,
        "category": "Accessories"
    }
}

# Shopping cart
cart = []

# Promotional product codes
promo_items = {"P101", "P103"}

while True:

    print("\n===== BILLING SYSTEM =====")
    print("1. View Inventory")
    print("2. Add Product to Cart")
    print("3. Generate Invoice")
    print("4. Exit")

    try:
        choice = int(input("Enter your choice: "))
    except ValueError:
        print("Enter a valid number!")
        continue

    if choice == 1:
        print("\nSTORE INVENTORY")

        for code, details in inventory.items():
            print(code, details)

    elif choice == 2:
        billing_utils.add_to_cart(inventory, cart)

    elif choice == 3:
        print("\nInvoice Date and Time:")
        print(datetime.datetime.now())

        billing_utils.generate_invoice(
            inventory, cart, promo_items
        )

    elif choice == 4:
        print("Thank you for shopping!")
        break

    else:
        print("Invalid choice!")

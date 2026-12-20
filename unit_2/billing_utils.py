# Name: Tamanna Sindhu
# Roll No: 11513
# Unit: 3
# Question No: 3
import math
def add_to_cart(inventory, cart):
    code = input("Enter product code: ").upper()

    if code not in inventory:
        print("Invalid product code!")
        return

    quantity = int(input("Enter quantity: "))

    if quantity <= 0:
        print("Quantity must be positive!")
        return

    if quantity > inventory[code]["stock"]:
        print("Insufficient stock!")
        return

    cart.append({
        "code": code,
        "quantity": quantity
    })

    inventory[code]["stock"] -= quantity
    print("Product added to cart successfully!")


def generate_invoice(inventory, cart, promo_items):
    if not cart:
        print("Cart is empty!")
        return

    purchased_codes = set()
    categories = set()
    amounts = []

    print("\n========== STORE INVOICE ==========")

    for item in cart:
        code = item["code"]
        quantity = item["quantity"]

        product = inventory[code]
        amount = product["price"] * quantity

        amounts.append(amount)
        purchased_codes.add(code)
        categories.add(product["category"])

        print(product["name"], "x", quantity, "=", amount)

    subtotal = math.fsum(amounts)

    # Set operations
    eligible_promos = purchased_codes.intersection(promo_items)

    print("\nUnique Categories:", categories)
    print("Promotional Items:", eligible_promos)

    # Tiered discount
    if subtotal >= 500:
        discount_rate = 0.10
    elif subtotal >= 200:
        discount_rate = 0.05
    else:
        discount_rate = 0

    discount = subtotal * discount_rate
    taxable_amount = subtotal - discount

    # GST calculation
    gst = taxable_amount * 0.05
    total = taxable_amount + gst

    print("\nSubtotal:", round(subtotal, 2))
    print("Discount:", round(discount, 2))
    print("GST (5%):", round(gst, 2))
    print("Final Amount:", round(total, 2))

    print("===================================")

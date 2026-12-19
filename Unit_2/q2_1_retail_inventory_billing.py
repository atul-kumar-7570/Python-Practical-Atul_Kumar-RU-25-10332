# Name: Atul Kumar
# ERP : RU-25-10332
# Unit: 2 - Python Collections, Modules & Functions
# Question: 2.1 - Modular Retail Inventory & Billing System

import math
import datetime

import billing_utils as bu

inventory = {
    "G101": {"name": "Rice 5kg", "price": 320.0, "stock": 50, "category": "Grocery"},
    "G102": {"name": "Cooking Oil 1L", "price": 150.0, "stock": 40, "category": "Grocery"},
    "E201": {"name": "Bluetooth Speaker", "price": 1999.0, "stock": 10, "category": "Electronics"},
    "E202": {"name": "USB Cable", "price": 249.0, "stock": 100, "category": "Electronics"},
    "S301": {"name": "Notebook Pack", "price": 180.0, "stock": 60, "category": "Stationery"},
    "C401": {"name": "Cotton T-Shirt", "price": 599.0, "stock": 25, "category": "Clothing"},
}
promo_categories = {"Electronics", "Stationery"}  # promotional categories
cart = []  # list of (code, qty)


def show_inventory():
    print(f"\n{'Code':<7}{'Item':<20}{'Category':<13}{'Price':>10}{'Stock':>7}")
    for code, d in inventory.items():
        print(f"{code:<7}{d['name']:<20}{d['category']:<13}{d['price']:>10.2f}{d['stock']:>7}")


def add_to_cart():
    code = input("Item code: ").strip().upper()
    if code not in inventory:
        print("  Unknown item code.")
        return
    try:
        qty = int(input("Quantity: "))
    except ValueError:
        print("  Quantity must be a whole number.")
        return
    if qty <= 0 or qty > inventory[code]["stock"]:
        print(f"  Invalid quantity (available: {inventory[code]['stock']}).")
        return
    cart.append((code, qty))
    inventory[code]["stock"] -= qty
    print(f"  Added {qty} x {inventory[code]['name']}.")


def print_invoice():
    if not cart:
        print("  Cart is empty.")
        return
    now = datetime.datetime.now()
    print("\n" + "=" * 62)
    print("                    RETAIL INVOICE")
    print(f"        Date/Time: {now.strftime('%d-%m-%Y %H:%M:%S')}")
    print("=" * 62)
    print(f"{'Item':<22}{'Qty':>5}{'Price':>12}{'Amount':>14}")
    subtotal = gst_total = 0.0
    for code, qty in cart:
        d = inventory[code]
        amt = bu.line_total(d["price"], qty)
        subtotal += amt
        gst_total += bu.gst_for(d["category"], amt)
        print(f"{d['name']:<22}{qty:>5}{d['price']:>12.2f}{amt:>14.2f}")
    rate = bu.get_discount_rate(subtotal)
    discount = subtotal * rate
    grand = math.ceil((subtotal - discount + gst_total) * 100) / 100
    print("-" * 62)
    print(f"{'Subtotal':<43}{bu.format_money(subtotal):>19}")
    print(f"{'Discount (' + str(int(rate * 100)) + '%)':<43}{'-' + bu.format_money(discount):>19}")
    print(f"{'GST':<43}{bu.format_money(gst_total):>19}")
    print(f"{'GRAND TOTAL':<43}{bu.format_money(grand):>19}")
    print("=" * 62)

    cats = bu.unique_categories(cart, inventory)
    print("Unique categories purchased :", sorted(cats))
    print("Promotional categories bought:", sorted(cats & promo_categories) or "None")
    print("Promo categories not bought  :", sorted(promo_categories - cats) or "None")


def main():
    while True:
        print("\n1.Show inventory  2.Add to cart  3.View cart  4.Print invoice  0.Exit")
        ch = input("Choice: ").strip()
        if ch == "1":
            show_inventory()
        elif ch == "2":
            add_to_cart()
        elif ch == "3":
            print("Cart:", [(inventory[c]["name"], q) for c, q in cart] or "empty")
        elif ch == "4":
            print_invoice()
        elif ch == "0":
            break
        else:
            print("  Invalid choice.")


if __name__ == "__main__":
    main()

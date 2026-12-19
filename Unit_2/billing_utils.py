# Name: Atul Kumar
# Roll No: ERP : RU-25-10332
# Unit: 2 - Python Collections, Modules & Functions
# Question: 2.1 - helper module (billing_utils.py)

GST_RATES = {"Grocery": 0.05, "Electronics": 0.18, "Stationery": 0.12, "Clothing": 0.12}


def get_discount_rate(subtotal):
    """Tiered discount based on subtotal."""
    if subtotal >= 10000:
        return 0.15
    if subtotal >= 5000:
        return 0.10
    if subtotal >= 2000:
        return 0.05
    return 0.0


def line_total(price, qty):
    return price * qty


def gst_for(category, amount):
    return amount * GST_RATES.get(category, 0.18)


def unique_categories(cart, inventory):
    """Set of unique categories purchased."""
    return {inventory[code]["category"] for code, _ in cart}


def format_money(value):
    return f"Rs. {value:,.2f}"

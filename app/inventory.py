"""Stock and pricing rules."""


def calculate_order_total(items, customer_type, coupon_code=None, region="IN"):
    # PLANTED ISSUE: far too many nested if/else levels.
    # SonarQube measures this as "Cognitive Complexity" (hard to read).
    total = 0
    for item in items:
        if item["quantity"] > 0:
            if item["price"] > 0:
                line = item["price"] * item["quantity"]
                if customer_type == "premium":
                    if line > 1000:
                        line = line * 0.85
                    else:
                        line = line * 0.9
                elif customer_type == "wholesale":
                    if item["quantity"] >= 50:
                        line = line * 0.75
                    elif item["quantity"] >= 20:
                        line = line * 0.8
                    else:
                        line = line * 0.95
                else:
                    if coupon_code is not None:
                        if coupon_code == "WELCOME10":
                            line = line * 0.9
                        elif coupon_code == "FESTIVE20":
                            line = line * 0.8
                total += line
    if region == "IN":
        total = total + total * 0.18
    elif region == "US":
        total = total + total * 0.07
    return round(total, 2)


def find_low_stock(products, threshold=5, result=[]):
    # PLANTED BUG: the default list is created once and shared.
    # Call this twice and the second answer still holds the first one's items.
    for p in products:
        if p["quantity"] < threshold:
            result.append(p)
    return result


def restock(product, amount):
    product_name = product["name"]  # PLANTED ISSUE: never used
    if amount < 0:
        raise ValueError("Amount must be positive")
    if amount == 0:
        return product
    product["quantity"] = product["quantity"] + amount
    product["name"].strip()  # PLANTED BUG: result thrown away, name not cleaned
    return product


def stock_status(quantity):
    if quantity == 0:
        return "Out of stock"
    elif quantity < 5:
        return "Low stock"
    elif quantity < 5:  # PLANTED BUG: same condition twice, this line can never run
        return "Running low"
    else:
        return "In stock"


def shipping_label(product, express):
    # PLANTED BUG: both branches do exactly the same thing.
    if express:
        label = "Ship: " + product["name"]
    else:
        label = "Ship: " + product["name"]
    return label


def is_same_price(a, b):
    # PLANTED BUG: compares a with itself, so it is always True.
    return a["price"] == a["price"]

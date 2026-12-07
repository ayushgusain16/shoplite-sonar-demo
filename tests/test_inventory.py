from app import inventory


def test_regular_customer_india_adds_gst():
    items = [{"price": 100, "quantity": 2}]
    assert inventory.calculate_order_total(items, "regular") == 236.0


def test_premium_customer_gets_discount():
    items = [{"price": 100, "quantity": 2}]
    assert inventory.calculate_order_total(items, "premium", region="US") == 192.6


def test_stock_status():
    assert inventory.stock_status(0) == "Out of stock"
    assert inventory.stock_status(3) == "Low stock"
    assert inventory.stock_status(10) == "In stock"


def test_restock_adds_quantity():
    product = {"name": "Pen", "quantity": 4}
    assert inventory.restock(product, 6)["quantity"] == 10

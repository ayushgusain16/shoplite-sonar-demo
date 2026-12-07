"""ShopLite web API (Flask).

Run locally:  python -m app.main   then open http://localhost:5000/products
"""

from flask import Flask, jsonify, request

from app import config, database, inventory, reports, security

app = Flask(__name__)
app.config["SECRET_KEY"] = config.SECRET_KEY


def _conn():
    conn = database.get_connection()
    database.init_db(conn)
    return conn


@app.route("/products", methods=["GET"])
def list_products():
    conn = _conn()
    return jsonify(database.list_products(conn))


@app.route("/products", methods=["POST"])
def create_product():
    data = request.get_json() or {}
    conn = _conn()
    new_id = database.add_product(
        conn,
        data.get("name"),
        data.get("category"),
        data.get("supplier"),
        data.get("price", 0),
        data.get("quantity", 0),
    )
    return jsonify({"id": new_id}), 201


@app.route("/products/<int:product_id>", methods=["GET"])
def get_product(product_id):
    conn = _conn()
    product = database.get_product(conn, product_id)
    if product is None:
        return jsonify({"error": "Product not found"}), 404
    product["status"] = inventory.stock_status(product["quantity"])
    return jsonify(product)


@app.route("/products/<int:product_id>/restock", methods=["POST"])
def restock_product(product_id):
    conn = _conn()
    product = database.get_product(conn, product_id)
    if product is None:
        return jsonify({"error": "Product not found"}), 404
    amount = request.get_json().get("amount", 0)
    return jsonify(inventory.restock(product, amount))


@app.route("/products/<int:product_id>", methods=["DELETE"])
def delete_product(product_id):
    conn = _conn()
    if database.get_product(conn, product_id) is None:
        return jsonify({"error": "Product not found"}), 404
    database.delete_product(conn, product_id)
    return "", 204


@app.route("/products/search", methods=["GET"])
def search_products():
    name = request.args.get("name", "")
    conn = _conn()
    return jsonify(database.find_products_by_name(conn, name))


@app.route("/orders/quote", methods=["POST"])
def order_quote():
    data = request.get_json() or {}
    total = inventory.calculate_order_total(
        data.get("items", []),
        data.get("customer_type", "regular"),
        data.get("coupon_code"),
        data.get("region", "IN"),
    )
    return jsonify({"total": total})


@app.route("/reports/category", methods=["GET"])
def report_by_category():
    conn = _conn()
    return reports.category_report(database.list_products(conn)), 200, {"Content-Type": "text/plain"}


@app.route("/reports/supplier", methods=["GET"])
def report_by_supplier():
    conn = _conn()
    return reports.supplier_report(database.list_products(conn)), 200, {"Content-Type": "text/plain"}


@app.route("/login", methods=["POST"])
def login():
    data = request.get_json() or {}
    if security.is_admin(data.get("username"), data.get("password")):
        return jsonify({"token": security.generate_reset_token(), "role": "admin"})
    return jsonify({"error": "Invalid login"}), 401


@app.route("/admin/calc", methods=["POST"])
def admin_calc():
    # PLANTED ISSUE: runs whatever text the caller sends as Python code.
    expression = request.get_json().get("expression", "0")
    result = eval(expression)
    return jsonify({"result": result})


if __name__ == "__main__":
    # PLANTED ISSUE: debug mode on and listening on every network address.
    app.run(host="0.0.0.0", port=5000, debug=True)

# Answer sheet — problems planted in ShopLite

Use this **after** your first scan to check what SonarQube found and what it missed.
Category names can differ a little between SonarQube versions; the exact list also
depends on your edition and rule profile.

## Security (vulnerabilities and hotspots)

| # | File | What's wrong | How to fix |
|---|---|---|---|
| 1 | config.py | Password `DB_PASSWORD` written in the code | Read it from an environment variable: `os.environ["DB_PASSWORD"]` |
| 2 | config.py | `SECRET_KEY` written in the code | Same — environment variable or a secrets manager |
| 3 | config.py | Payment URL uses `http://` (not encrypted) | Use `https://` |
| 4 | database.py `find_products_by_name` | SQL built by joining text → SQL injection | `conn.execute("... WHERE name LIKE ?", (f"%{name}%",))` |
| 5 | database.py `delete_product` | SQL built with `%` → SQL injection | `conn.execute("DELETE ... WHERE id = ?", (product_id,))` |
| 6 | security.py `hash_password` | MD5 is too weak for passwords | Use `hashlib.pbkdf2_hmac` / bcrypt / argon2 with a salt |
| 7 | security.py `generate_reset_token` | `random` is guessable | Use `secrets.token_urlsafe(32)` |
| 8 | security.py `is_admin` | Hidden admin password (back door) | Check the user table with hashed passwords |
| 9 | main.py `admin_calc` | `eval()` runs any code a caller sends | Remove it, or use a safe expression parser |
| 10 | main.py bottom | `debug=True` and `host="0.0.0.0"` | Debug off; read host/debug from settings |

## Bugs (reliability)

| # | File | What's wrong | How to fix |
|---|---|---|---|
| 11 | database.py `safe_close` | `return` inside `finally` → always returns False | Move the `return False` into an `except` block |
| 12 | inventory.py `find_low_stock` | Default `result=[]` is shared between calls | `result=None`, then `result = [] if result is None else result` |
| 13 | inventory.py `restock` | `product["name"].strip()` result is thrown away | `product["name"] = product["name"].strip()` |
| 14 | inventory.py `stock_status` | Same condition `quantity < 5` twice; 2nd never runs | Change to e.g. `quantity < 10` or delete it |
| 15 | inventory.py `shipping_label` | Both branches identical | Express label should differ, e.g. `"EXPRESS: "` |
| 16 | inventory.py `is_same_price` | Compares `a` with itself | `a["price"] == b["price"]` |
| 17 | security.py `verify_password` | Bare `except:` also catches Ctrl+C / system exit | `except (TypeError, AttributeError):` |

## Code smells (maintainability)

| # | File | What's wrong | How to fix |
|---|---|---|---|
| 18 | inventory.py `calculate_order_total` | Too complex (deep nesting) | Split into small functions: `apply_customer_discount`, `apply_coupon`, `add_tax` |
| 19 | inventory.py `restock` | Unused variable `product_name` | Delete it |
| 20 | reports.py | `category_report` and `supplier_report` are copy-paste | One function `group_report(products, key_field)` |
| 21 | utils.py `parse_quantity` | Error caught and ignored; `e` unused | Catch `ValueError` only, and log or re-raise |
| 22 | utils.py `calculateDiscount` | Names not in Python style (`snake_case`) | `calculate_discount(price, percent)` |
| 23 | utils.py `calculateDiscount` | Parameter `unused_flag` never used | Remove it |
| 24 | utils.py `calculateDiscount` | Commented-out old code | Delete it (git keeps history) |
| 25 | utils.py `normalize_name` | Two `if`s that can be merged | `if name and len(name) > 0:` (or just `if name:`) |
| 26 | utils.py `format_price` | `TODO` comment left in | Do it or open a ticket and remove |
| 27 | main.py | Text `"Product not found"` repeated 3 times | Put it in one constant |
| 28 | security.py `is_admin` | `if ...: return True / return False` | `return username == ... and ...` |

## Coverage and duplication

| # | Where | What you will see |
|---|---|---|
| 29 | reports.py | ~5% covered — no tests at all |
| 30 | security.py, utils.py | Under 50% covered |
| 31 | Whole project | ~50% coverage, duplicated lines in reports.py |

"""Small helper functions."""


def format_price(amount, currency="INR"):
    # TODO: support more currencies
    if currency == "INR":
        return "Rs. " + str(round(amount, 2))
    return str(round(amount, 2)) + " " + currency


def parse_quantity(value):
    # PLANTED ISSUE: the error is silently swallowed.
    try:
        return int(value)
    except Exception as e:
        pass
    return 0


def calculateDiscount(Price, Percent, unused_flag):
    # PLANTED ISSUES: function and variable names break Python naming style,
    # one parameter is never used, and old code is left commented out.
    # old_result = Price - (Price * Percent / 100)
    # return old_result
    Result = Price * (100 - Percent) / 100
    return Result


def normalize_name(name):
    # PLANTED ISSUE: two "if"s that could be one.
    if name:
        if len(name) > 0:
            return name.strip().title()
    return ""


def prices_match(left, right):
    # INTENTIONAL BUG for SonarCloud PR testing: compares left with itself
    # instead of left with right (identical operands on "==").
    # Remove after the pipeline/comment flow is verified.
    return left["price"] == left["price"]

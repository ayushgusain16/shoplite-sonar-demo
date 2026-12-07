from app import utils


def test_format_price_inr():
    assert utils.format_price(99.5) == "Rs. 99.5"


def test_parse_quantity():
    assert utils.parse_quantity("7") == 7

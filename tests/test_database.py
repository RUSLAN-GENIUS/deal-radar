import pytest

from database import Database, InvalidPriceDataError


def test_find_drops_returns_product_with_lower_price():
    db = Database()
    db.record_price("phone", 1000)
    db.record_price("phone", 800)

    drops = db.find_drops()

    assert len(drops) == 1
    assert drops[0]["product_id"] == "phone"
    assert drops[0]["old_price"] == 1000
    assert drops[0]["new_price"] == 800


def test_find_drops_ignores_price_increase():
    db = Database()
    db.record_price("phone", 800)
    db.record_price("phone", 1000)

    assert db.find_drops() == []


def test_find_drops_ignores_unchanged_price():
    db = Database()
    db.record_price("phone", 500)
    db.record_price("phone", 500)

    assert db.find_drops() == []


def test_find_drops_returns_multiple_products():
    db = Database()
    db.record_price("phone", 1000)
    db.record_price("phone", 800)
    db.record_price("laptop", 2000)
    db.record_price("laptop", 1500)

    assert len(db.find_drops()) == 2


def test_find_drops_ignores_products_without_history():
    db = Database()
    db.record_price("phone", 1000)

    assert db.find_drops() == []


def test_invalid_price_raises_exception():
    db = Database()

    with pytest.raises(InvalidPriceDataError):
        db.record_price("phone", -100)


def test_invalid_product_id_raises_exception():
    db = Database()

    with pytest.raises(InvalidPriceDataError):
        db.record_price("", 1000)

def test_boolean_price_raises_exception():
    db = Database()

    with pytest.raises(InvalidPriceDataError):
        db.record_price("phone", True)

def test_boolean_price_raises_exception():
    db = Database()

    with pytest.raises(InvalidPriceDataError):
        db.record_price("phone", True)
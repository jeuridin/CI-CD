import pytest
from app.discount import final_price

def test_amount_1000():
    assert final_price(1000) == 1000

def test_amount_4999():
    assert final_price(4999) == 4999

def test_amount_5000():
    assert final_price(5000) == 4750

def test_amount_zero():
    with pytest.raises(ValueError):
        final_price(0)

def test_amount_negative():
    with pytest.raises(ValueError):
        final_price(-1)

        
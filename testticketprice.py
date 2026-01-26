import pytest
from ticketprice import calculate_ticket_price


# --- ПОЗИТИВНЫЕ СЦЕНАРИИ ---

def test_economy_without_baggage_fee():
    result = calculate_ticket_price(2000, 10, "economy")
    assert result == 2000


def test_economy_with_baggage_fee():
    result = calculate_ticket_price(2000, 25, "economy")
    assert result == 2500


def test_business_class_with_overweight():
    result = calculate_ticket_price(2000, 30, "business")
    assert result == (2000 + 500) * 1.5


# --- НЕГАТИВНЫЕ СЦЕНАРИИ ---

def test_base_price_too_low():
    with pytest.raises(ValueError, match="ниже минимального"):
        calculate_ticket_price(500, 10, "economy")


def test_negative_baggage_weight():
    with pytest.raises(ValueError, match="отрицательным"):
        calculate_ticket_price(2000, -5, "economy")


def test_invalid_service_class():
    with pytest.raises(ValueError, match="класс обслуживания"):
        calculate_ticket_price(2000, 10, "vip")

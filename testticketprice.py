import pytest
from ticketprice import calculate_ticket_price

# ПОЗИТИВНЫЕ СЦЕНАРИИ

def test_economy_without_baggage_fee():
    result = calculate_ticket_price(2000, 10, "economy")
    assert result == 2000


def test_economy_with_baggage_fee():
    result = calculate_ticket_price(2000, 25, "economy")
    assert result == 2500


def test_business_class_with_overweight():
    result = calculate_ticket_price(2000, 30, "business")
    assert result == (2000 + 500) * 1.5

# НЕГАТИВНЫЕ СЦЕНАРИИ

def test_base_price_too_low():
    with pytest.raises(ValueError, match="ниже минимального"):
        calculate_ticket_price(500, 10, "economy")


def test_negative_baggage_weight():
    with pytest.raises(ValueError, match="отрицательным"):
        calculate_ticket_price(2000, -5, "economy")


def test_invalid_service_class():
    with pytest.raises(ValueError, match="класс обслуживания"):
        calculate_ticket_price(2000, 10, "vip")

# ГРАНИЧНЫЕ ЗНАЧЕНИЯ

def test_zero_baggage_weight():
    """Вес багажа = 0"""
    result = calculate_ticket_price(2000, 0, "economy")
    assert result == 2000


def test_baggage_exactly_limit():
    """Вес багажа ровно 20 кг (доплата не применяется)"""
    result = calculate_ticket_price(2000, 20, "economy")
    assert result == 2000


def test_base_price_min_limit():
    """Базовая стоимость равна минимально допустимой"""
    result = calculate_ticket_price(1000, 10, "economy")
    assert result == 1000


def test_business_without_baggage_overweight():
    """Бизнес-класс без перевеса"""
    result = calculate_ticket_price(2000, 15, "business")
    assert result == 2000 * 1.5

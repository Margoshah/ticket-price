MIN_PRICE = 1000
BAGGAGE_LIMIT = 20
BAGGAGE_FEE = 500
BUSINESS_COEF = 1.5


def calculate_ticket_price(base_price, baggage_weight, service_class):
    if base_price < MIN_PRICE:
        raise ValueError("Базовая стоимость ниже минимального тарифа")

    if baggage_weight < 0:
        raise ValueError("Вес багажа не может быть отрицательным")

    total = base_price

    if baggage_weight > BAGGAGE_LIMIT:
        total += BAGGAGE_FEE

    if service_class == "business":
        total *= BUSINESS_COEF
    elif service_class != "economy":
        raise ValueError("Некорректный класс обслуживания")

    return total

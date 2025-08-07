def get_price_in_currency(country):
    base_price_usd = 100  # Assume base price

    conversion_rates = {
        "IN": ("INR", base_price_usd * 83),
        "US": ("USD", base_price_usd),
        "FR": ("EUR", base_price_usd * 0.9),
        "ES": ("EUR", base_price_usd * 0.9)
    }

    currency, price = conversion_rates.get(country.upper(), ("USD", base_price_usd))
    return {"currency": currency, "price": round(price, 2)}

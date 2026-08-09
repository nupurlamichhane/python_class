TAX_RATE = 0.13   # 13% VAT


def apply_discount(price, percent):
    discount_amount = price * (percent / 100)
    price_after_discount = price - discount_amount
    return price_after_discount


def apply_tax(price):
    tax_amount = price * TAX_RATE
    price_with_tax = price + tax_amount
    return price_with_tax


def final_price(price, discount_pct):
    discounted_price = apply_discount(price, discount_pct)
    price_after_tax = apply_tax(discounted_price)
    return price_after_tax
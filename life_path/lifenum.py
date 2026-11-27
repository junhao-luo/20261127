# D1478228_陳振康
from digits import digit_sum


def life_number(n):
    if n < 10:
        return n
    return life_number(digit_sum(n))

# D1478228_陳振康
def cups_needed(h):
    if h == 0:
        return 0
    return h + cups_needed(h - 1)

# D1478320_房健雄
from pyramid import cups_needed


def max_height(cups, h):
    if cups_needed(h) > cups:
        return h - 1
    return max_height(cups, h + 1)

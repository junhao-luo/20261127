# D1478320_房健雄
from lifenum import life_number


def build_numbers(names, birthdays):
    numbers = {}
    for i in range(len(names)):
        numbers[names[i]] = life_number(birthdays[i])
    return numbers

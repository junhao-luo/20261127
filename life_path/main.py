# D1478289_羅俊豪
from people import build_numbers
from tally import count_numbers


def main():
    n = int(input())
    names = []
    birthdays = []
    for i in range(n):
        name, birthday = input().split()
        names.append(name)
        birthdays.append(int(birthday))
    numbers = build_numbers(names, birthdays)
    for name in numbers:
        print(name + "：生命靈數 " + str(numbers[name]))
    counts = count_numbers(numbers)
    for k in counts:
        print("靈數 " + str(k) + "：" + str(counts[k]) + " 人")


if __name__ == "__main__":
    main()

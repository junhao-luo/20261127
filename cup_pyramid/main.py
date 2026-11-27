# D1478289_羅俊豪
from cups import build_cups
from report import make_report


def main():
    teams = input().split()
    n = int(input())
    givers = []
    counts = []
    for i in range(n):
        name, count = input().split()
        givers.append(name)
        counts.append(int(count))
    cups = build_cups(teams, givers, counts)
    for line in make_report(cups):
        print(line)


if __name__ == "__main__":
    main()

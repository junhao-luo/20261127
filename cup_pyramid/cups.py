# D1478109_陳雷合
def build_cups(teams, givers, counts):
    cups = {}
    for team in teams:
        cups[team] = 0
    for i in range(len(givers)):
        if givers[i] in cups:
            cups[givers[i]] += counts[i]
    return cups

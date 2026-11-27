# D1529760_郭彥均
from pyramid import cups_needed
from height import max_height


def make_report(cups):
    lines = []
    for team in cups:
        h = max_height(cups[team], 1)
        if h == 0:
            lines.append(team + "：杯子不夠疊一層")
        else:
            r = cups[team] - cups_needed(h)
            lines.append(team + "：疊 " + str(h) + " 層，剩 " + str(r) + " 個")
    return lines

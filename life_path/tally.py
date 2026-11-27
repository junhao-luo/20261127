# D1529760_郭彥均
def count_numbers(numbers):
    counts = {}
    for k in range(1, 10):
        total = 0
        for value in numbers.values():
            if value == k:
                total += 1
        if total > 0:
            counts[k] = total
    return counts

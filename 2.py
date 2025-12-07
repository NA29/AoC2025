def is_invalid(n: int) -> bool:
    s = str(n)
    L = len(s)

    if L % 2 != 0:
        return False

    half = L // 2
    return s[:half] == s[half:]


def day_2():
    with open("2_input.txt", "r") as f:
        ranges = f.read().strip().split(",")

    invalid_sum = 0

    for r in ranges:
        start, end = map(int, r.split("-"))

        for n in range(start, end + 1):
            if is_invalid(n):
                invalid_sum += n

    print(invalid_sum)
    return invalid_sum


day_2()

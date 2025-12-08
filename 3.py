def day_3():
    total = 0
    with open("3_input.txt") as f:
        for line in f:
            digs = line.strip()
            best = 0
            
            for i in range(len(digs)):
                for j in range(i + 1, len(digs)):
                    value = int(digs[i] + digs[j])
                    if value > best:
                        best = value
            
            total += best
    return total


print(day_3())

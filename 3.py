

def day_3():
  with open("3_input.txt", "r") as f:
    lines = f.readlines()
    total_joltage = 0

    for line in lines:
      max_joltage = 0
      max1 = (0, 0)
      max2 = (0, 0)
      finished = False
      l = 0
      r = len(line) - 1

      while l <= r:
        if line[l] > line[r]:
          max1 = (line[l], l)
          r -= 1
          continue
        elif line[r] > line[l]:
          max1 = (line[r], r)
          l += 1
          continue
        else:
          l += 1
      
      l = max1[1]
      r = len(line) - 1
      while l <= r:
        if line[l] > line[r]:
          max2 = (line[l], l)
          r -= 1
          continue
        elif line[r] > line[l]:
          max2 = (line[r], r)
          l += 1
          continue
        else:
          l += 1
      max_joltage = str(max1[0]) + str(max2[0])
      total_joltage += int(max_joltage)
    return total_joltage
print(day_3())
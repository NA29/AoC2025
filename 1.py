
def day_1():
  print("--- Entering Program ---")
  with open ("1_input.txt", "r") as f:
    lines = f.readlines()
    lines = [line.strip() for line in lines]

    curr = 50
    zeroes = 0

    for l in lines:
      dir = l[0]
      amt = int(l[1:])
      
      prev = curr
      if dir == "R":
          curr = ( curr + amt ) % 100
      elif dir == "L":
        curr = ( curr - amt ) % 100
        # mod handles negative values by subtraction from denominator

      zeroes += 1 if curr == 0 else 0
    
    return zeroes
  
print(day_1())
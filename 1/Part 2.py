import numpy as np 

with open("input1.txt", "r") as f:
    data = f.read().splitlines()

data.sort()
current = None

streak = 0
first = {"streak_high" : 999,
         "winner" : None}
second = {"streak_high" : 999,
          "winner" : None}
third = {"streak_high" : 999,
         "winner" : None}


for i in range(len(data)):
    last = current
    current = int(data[i])
    if last is None:
        continue 
    if last == current:
        streak += 1
    else : 
        
        if streak < first["streak_high"]:
            third = second
            second = first
            first = {"streak_high" : streak,
                     "winner" : last}
        elif streak < second["streak_high"]:
            third = second
            second = {"streak_high" : streak,
                      "winner" : last}
        elif streak < third["streak_high"]:
            third = {"streak_high" : streak,
                     "winner" : last}

        streak = 0



print(f"First: {first['winner']} with a streak of {first['streak_high']}")
print(f"Second: {second['winner']} with a streak of {second['streak_high']}")
print(f"Third: {third['winner']} with a streak of {third['streak_high']}")

result = first['winner'] * second['winner'] * third['winner']

print(f"{result=}")

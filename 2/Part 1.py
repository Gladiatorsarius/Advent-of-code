with open("input.txt", "r") as f:
    data = f.read()

data = list(data)
data.insert(0, 'r')

current = None
current_number = None
counter = 0 
numbers = {'r': 1,
           'o' : 2,
           'y': 3,
           'g' : 4,
           'b': 5,
           'v': 6}

for i in range(len(data)):
    last = current
    last_number = current_number
    current = data[i]
    current_number = numbers[current]
    if last is None: 
        continue
    if last_number < current_number: 
        steps = current_number - last_number
    elif last_number > current_number:
        steps = 6 - (last_number - current_number)
    else: 
        steps = 6
    
    
    print(f"{last=}")
    print(f"{current=}")
    print(f"{last_number=}")
    print(f"{current_number=}")
    print(f"{steps=}")

    
    counter += steps

print(f"{counter=}")

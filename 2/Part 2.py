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

data = [numbers[i]for i in data]

data.sort()

data = list(reversed(data))

def move_1_to_front(list: list):
    index = list.index(1)
    before1 = list[:index]
    after1 = list[index:]
    list = after1 + before1
    return list

data = move_1_to_front(data)

print(f"{data=}")   

for i in range(len(data)):
    last_number = current_number
    current_number = data[i]
    if last_number is None: 
        continue
    if last_number < current_number: 
        steps = current_number - last_number
    elif last_number > current_number:
        steps = 6 - (last_number - current_number)
    else: 
        steps = 6

    
    
    counter += steps
    #print(f"{current_number=} {last_number=} {steps=} {counter=}")

print(f"{counter=}")

import itertools

with open("2026/input05.txt", "r") as file:
    input = file.readlines()
    input = [line[:-1] for line in input]

commands = input[0][1:-1].split("] [")

testcommands = "[9] [*9] [/2] [1->9] [oct] [bksp]"[1:-1].split("] [")

def apply_button(button, input):
    if button == 'bksp':
        if input < 10:
            return 0
        return int(str(input)[:-1])
    elif button == 'oct':
        return int(str(oct(input))[2:])
    elif button[0] == '*':
        return input * int(button[1:])
    elif button[0] == '/':
        return input // int(button[1:])
    elif button[1:3] == '->':
        return int(str(input).replace(button[0], button[-1]))
    else:
        return int(str(input) + button)

combos3 = itertools.product(commands,repeat=3)
combos2 = itertools.product(commands,repeat=2)
combos1 = commands

numbers = []
for combo in combos3:
    print(combo)
    val0 = 0
    val1 = apply_button(combo[0], val0)
    val2 = apply_button(combo[1], val1)
    val3 = apply_button(combo[2], val2)
    print(val1,val2,val3)
    numbers.append(val3)
for combo in combos2:
    print(combo)
    val0 = 0
    val1 = apply_button(combo[0], val0)
    val2 = apply_button(combo[1], val1)
    print(val1,val2)
    numbers.append(val2)
for combo in combos1:
    print(combo)
    val0 = 0
    val1 = apply_button(combo, val0)
    print(val1)
    numbers.append(val1)

values = set(numbers)
sumofvalues = sum(values)

# Part 2

all_values = values

still_going = True
while still_going:
    new_values = set()
    for value in all_values:
        for button in commands:
            if apply_button(button, value) < 10000:
                new_values.add(apply_button(button, value))
    extra_values = all_values.union(new_values)
    if len(extra_values) == len(all_values):
        print(sum(all_values))
        still_going = False
    all_values = extra_values





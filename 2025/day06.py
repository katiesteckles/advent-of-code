with open("2025/day06.txt", "r") as file:
    input = file.readlines()
    input = [line[:-1].split() for line in input]


def parse_calc(inputs, op):
    if op == "+":
        total = 0
        for item in inputs:
            total += item
    if op == "*":
        total = 1
        for item in inputs:
            total *= item
    return total


bigtotal = 0
for i in range(len(input[0])):
    inputs = []
    for j in range(4):
        inputs.append(int(input[j][i]))
    bigtotal += parse_calc(inputs, input[4][i])

print(bigtotal)

# Part 2

with open("2025/day06.txt", "r") as file:
    input2 = file.readlines()
    input2 = [[line[:-1][i] for i in range(len(line) - 1)] for line in input2]


def splitparse(biginput):
    totalnum = 0
    i = len(biginput[0])-1
    inputs = []
    while i >= 0:
        digits = []
        for j in range(3, -1, -1):
            print(i, j)
            if biginput[j][i].strip() != '':
                digits.append(int(biginput[j][i]))
        num = 0
        for k in range(len(digits)):
            num += (10 ** k) * digits[k]
        if num != 0:
            inputs.append(num)
        if biginput[4][i] != ' ':
            totalnum += parse_calc(inputs, biginput[4][i])
            inputs = []
        i += -1
    return totalnum


splitparse(input2)

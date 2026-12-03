with open("2025/day04.txt", "r") as file:
    input = file.readlines()
    input = ['.'+line[:-1]+'.' for line in input]

extraline = ['.'*len(input[0])]
input = extraline + input + extraline

testinput = ['..@@.@@@@.','@@@.@.@.@@','@@@@@.@.@@','@.@@@@..@.','@@.@@@@.@@','.@@@@@@@.@','.@.@.@.@@@','@.@@@.@@@@','.@@@@@@@@.','@.@.@@@.@.']
testinput = ['.'+line+'.' for line in testinput]
testextraline = ['.'*len(testinput[0])]
testinput = testextraline + testinput + testextraline

def count_valid_spots(input):
    validspots = []
    for y in range(len(input)):
        for x in range(len(input[0])):
            if input[y][x] == '@':
                adjacents = [input[y-1][x-1], input[y][x-1], input[y+1][x-1], input[y-1][x+1], input[y][x+1], input[y+1][x+1], input[y-1][x], input[y+1][x]]
                balecount = 0
                for spot in adjacents:
                    if spot == '@':
                        balecount += 1
                if balecount < 4:
                    if [x,y] not in validspots:
                        validspots.append([x,y])
    print(validspots)
    return validspots

len(count_valid_spots(testinput))

len(count_valid_spots(input))

# Part 2

import copy
import pprint
input0 = copy.deepcopy(input)

num_removed = 0
steps = 0
while True:
    removables = count_valid_spots(input0)
    input1 = copy.deepcopy(input0)
    pprint.pp(input1)
    for roll in removables:
        input1[roll[1]] = input1[roll[1]][:roll[0]] + '.' + input1[roll[1]][roll[0]+1:]
    num_removed += len(removables)
    steps += 1
    if input1 == input0:
        print(num_removed, steps)
        break
    else:
        input0 = copy.deepcopy(input1)

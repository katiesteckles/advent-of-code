with open("2025/day07.txt", "r") as file:
    input = file.readlines()
    input = [line[:-1] for line in input]

import copy

def find_thats(string, symb):
    hatslist = []
    while string.find(symb) >= 0:
        if len(hatslist) == 0:
            hatslist.append(string.find(symb))
        else:
            hatslist.append(string.find(symb)+hatslist[-1]+1)
        string = string[string.find(symb)+1:]
    return hatslist

def put_in_splits(input):
    active = copy.deepcopy(input)
    active[1] = active[1][:active[0].find('S')] + '|' + active[1][active[0].find('S')+1:] # put a | in below the S
    for i in range(1, len(active)):
        for pipe in find_thats(active[i-1], '|'): # go down the list and replace any . below a | with a |
            if active[i][pipe] == '.':
                active[i] = active[i][:pipe] + '|' + active[i][pipe+1:]
        for hat in find_thats(active[i], '^'): # go down the list and replace any ^ that has | above it with a |^|
            if active[i-1][hat] == '|':
                active[i] = active[i][:hat-1] + '|^|' + active[i][hat+2:]
    return active

input_splitted = put_in_splits(input)

# count how many ^ have a | above

count = 0
for i in range(len(input_splitted)):
    for hat in find_thats(input_splitted[i],'^'):
        if input_splitted[i-1][hat] == '|':
            count += 1

print(count)

# Part 2

# start from top and track each path; for each ^, count how many ways to get there and store it in a dict

hats_dict = dict()
for i in range(len(input_splitted)):
    for hat in find_thats(input_splitted[i],'^'):
        hats_dict[(i, hat)] = 0

def look_up(hatcoords, input):
    origins = []
    # find all the ways to get to a hat
    return origins


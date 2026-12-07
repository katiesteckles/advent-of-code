with open("2026/input07.txt", "r") as file:
    input = file.readlines()
    input = [line[:-1] for line in input]

ats = []
froms = []
bets = []

for line in input:
    if 'between' in line:
        bets.append([line.split(' ')[0], line.split(' ')[3], line.split(' ')[5]]) # take 0, 3,5 (three object names)
    if 'from' in line:
        froms.append([line.split(' ')[0], line.split(' ')[2].split(','),line.split(' ')[4]]) # take 0, 2 (pair of values), 4
    if 'is at' in line:
        ats.append([line.split(' ')[0],line.split(' ')[3].split(',')]) # take 0, 3 (pair of coords)

atsdict = {}
for at in ats:
    atsdict[at[0]] = (int(at[1][0]), int(at[1][1]))

fromsdict = {}
for fro in froms:
    fromsdict[fro[0]] = [(int(fro[1][0]), int(fro[1][1])), fro[2]]

betsdict = {}
for bet in bets:
    betsdict[bet[0]] = [bet[1], bet[2]]

import copy
all_locs = copy.deepcopy(atsdict)

# use the froms list to add the froms into all locs

for fro in fromsdict:
    if fromsdict[fro][1] in all_locs:
        all_locs[fro] = (all_locs[fromsdict[fro][1]][0] + fromsdict[fro][0][0], all_locs[fromsdict[fro][1]][1] + fromsdict[fro][0][1])

# use the bets list to add the bets in

for bet in betsdict:
    if betsdict[bet][0] in all_locs and betsdict[bet][1] in all_locs:
        # find which out of each coord is lower, find the difference, add to the lower one
        all_locs[bet] = (,)
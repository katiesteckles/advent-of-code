with open("2026/input06.txt", "r") as file:
    input = file.readlines()
    input = [line[:-1].split("-") for line in input]
    input = [[line[0], line[1].split(",")] for line in input]

testinput = [["7",["8"]],["6",["9","8"]],["1",["4","6"]],["5",["7","6","2"]],["9",["2","4"]],["3",["1"]],["8",["3"]]]

import copy

def build_all_connections(input):
    conx = {}
    for line in input:
        conx[line[0]] = set(line[1])
        for item in line[1]:
            if item not in conx:
                conx[item] = set([line[0]])
    for key in conx:
        for checkline in input:
            if key in checkline[1]:
                conx[key].update(set([checkline[0]]))
    return conx

conxdict = build_all_connections(input)

conxchop = copy.deepcopy(conxdict)
while len(conxchop) > 1:
    losers = set()
    for key in conxchop:
        if len(conxchop[key]) < 4:
            losers.add(key)
    for loser in losers:
        for chopkey in conxchop:
            conxchop[chopkey].discard(loser)
        del conxchop[loser]
    print(len(conxchop))

# Part 2

import math as maths

#build the outside frame of the grid

gridsize = int(maths.sqrt(len(conxdict)))

grid = [['.']*gridsize for i in range(gridsize)]

corners = [key for key in conxdict if len(conxdict[key]) == 2]
edges = [key for key in conxdict if len(conxdict[key]) == 3]

# place one corner
grid[0][0] = corners[0]

# top row
grid[0][1] = [edge for edge in edges if grid[0][0] in conxdict[edge]][0]
for x in range(2,len(grid[0])-1):
    grid[0][x] = [edge for edge in edges if grid[0][x-1] in conxdict[edge] and edge != grid[0][x-2]][0]
grid[0][-1] = [corner for corner in corners if grid[0][-2] in conxdict[corner]][0]

# right side
grid[1][-1] = [edge for edge in edges if grid[0][-1] in conxdict[edge] and edge != grid[0][-2]][0]
for y in range(2,len(grid)-1):
    grid[y][-1] = [edge for edge in edges if grid[y-1][-1] in conxdict[edge] and edge != grid[y-2][-1]][0]
grid[-1][-1] = [corner for corner in corners if grid[-2][-1] in conxdict[corner]][0]

# bottom edge
grid[-1][-2] = [edge for edge in edges if grid[-1][-1] in conxdict[edge] and edge != grid[-2][-1]][0]
for x in reversed(range(1,len(grid[0])-2)):
    grid[-1][x] = [edge for edge in edges if grid[-1][x+1] in conxdict[edge] and edge != grid[-1][x+2]][0]
grid[-1][0] = [corner for corner in corners if grid[-1][1] in conxdict[corner]][0]

# left side
grid[1][0] = [edge for edge in edges if grid[0][0] in conxdict[edge] and edge != grid[0][1]][0]
for y in range(2,len(grid)-1):
    grid[y][0] = [edge for edge in edges if grid[y-1][0] in conxdict[edge] and edge != grid[y-2][0]][0]

for line in grid:
    print(line)

def fill_in_row(grid, conxdict, lev):
    # put in first row
    grid[lev][lev] = [key for key in conxdict if grid[lev][lev-1] in conxdict[key] and grid[lev-1][lev] in conxdict[key] and key != grid[lev-1][lev-1]][0]
    for x in range(lev+1, len(grid[0]) - lev):
        grid[lev][x] = [key for key in conxdict if grid[lev][x - 1] in conxdict[key] and grid[lev-1][x] in conxdict[key] and key != grid[lev-1][x-1]][0]
    print("top row ok")

    # right side
    for y in range(lev+1, len(grid) - lev):
        grid[y][-(lev+1)] = [key for key in conxdict if grid[y - 1][-(lev+1)] in conxdict[key] and grid[y][-lev] and key != grid[y-1][-lev]][0]
    print("right side ok")

    # bottom edge
    for x in reversed(range(lev, len(grid[0]) - lev)):
        grid[-(lev+1)][x] = [key for key in conxdict if grid[-(lev+1)][x + 1] in conxdict[key] and grid[-lev][x] in conxdict[key] and key != grid[-lev][x+1]][0]
    print("bottom edge ok")

    # left side
    for y in range(lev+1, len(grid) - (lev+1)):
        grid[y][lev] = [key for key in conxdict if grid[y - 1][lev] in conxdict[key] and grid[y][lev-1] in conxdict[key] and key != grid[y-1][lev-1]][0]
    print("left side ok")

    for line in grid:
        print(line)

    return grid



def fill_grid(grid, conxdict):
    for y in range(len(grid)):
        for x in range(len(grid[0])):
            if grid[y][x] == ".":
                grid[y][x] = [key for key in conxdict if grid[y][x - 1] in conxdict[key] and grid[y-1][x] in conxdict[key] and key != grid[y-1][x-1]][0]
    for line in grid:
        print(line)
    return grid

newgrid = copy.deepcopy(grid)
fill_grid(newgrid, conxdict)

def find_lights_set(grid, lightset):
    lights = {}
    for y in range(len(grid)):
        for x in range(len(grid[0])):
            if grid[y][x] in lightset:
                lights[int(grid[y][x])] = (x,y)
    return lights

mylights = find_lights_set(newgrid, {'1','2','3'})

lights = {
    1: (47,30),
    2: (29,59),
    3: (56,35)
}

# The light with ID 1 goes at coordinates 47,30.
# The light with ID 2 goes at coordinates 29,59.
# The light with ID 3 goes at coordinates 56,35.

def find_light_diffs(lights):
    from1to2 = (lights[1][0]-lights[2][0], lights[1][1]-lights[2][1])
    from2to3 = (lights[2][0]-lights[3][0], lights[2][1]-lights[3][1])
    from3to1 = (lights[3][0]-lights[1][0], lights[3][1]-lights[1][1])
    return([from1to2,from2to3,from3to1])

diffs = find_light_diffs(lights)
mydiffs = find_light_diffs(mylights)

orientedgrid = [['.']*gridsize for i in range(gridsize)]
for y in range(len(newgrid)):
    for x in range(len(newgrid[0])):
        orientedgrid[y][x] = newgrid[y][-x] #try different combinations here until it looks the same

orientedlights = find_lights_set(orientedgrid, {'1','2','3'})
orienteddiffs = find_light_diffs(orientedlights)

print(diffs)
print(orienteddiffs)
print(mydiffs)

for y in range(len(orientedgrid)):
    for x in range(len(orientedgrid[0])):
        if orientedgrid[y][x] == '2026':
            print(y,x)

# light 1 in oriented grid is at 27,5; 2026 is at 10,28
# light 1 in grid they said is at 47,30 so I need 10+20, 28+25 = 30, 53
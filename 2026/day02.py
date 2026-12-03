with open("2026/input02.txt", "r") as file:
    input = file.readlines()
    input = [line[:-1] for line in input][0]

colours = "roygbv"

testinput = "obbvb"

dist = {
    ("r","o"): 1,
    ("o","y"): 1,
    ("y","g"): 1,
    ("g", "b"): 1,
    ("b", "v"): 1,
    ("v", "r"): 1,
    ("r", "y"): 2,
    ("o", "g"): 2,
    ("y", "b"): 2,
    ("g", "v"): 2,
    ("b", "r"): 2,
    ("v", "o"): 2,
    ("r", "g"): 3,
    ("o", "b"): 3,
    ("y", "v"): 3,
    ("g", "r"): 3,
    ("b", "o"): 3,
    ("v", "y"): 3,
    ("r", "b"): 4,
    ("o", "v"): 4,
    ("y", "r"): 4,
    ("g", "o"): 4,
    ("b", "y"): 4,
    ("v", "g"): 4,
    ("r", "v"): 5,
    ("o", "r"): 5,
    ("y", "o"): 5,
    ("g", "y"): 5,
    ("b", "g"): 5,
    ("v", "b"): 5,
    ("r", "r"): 6,
    ("o", "o"): 6,
    ("y", "y"): 6,
    ("g", "g"): 6,
    ("b", "b"): 6,
    ("v", "v"): 6
}

total = 0
currencol = "r"

for i in range(len(input)):
    print(currencol, total)
    total += dist[(currencol, input[i])]
    currencol = colours[total % 6]
print(currencol, total)

# Part 2

counts = {}
for i in range(len(input)):
    if input[i] in counts:
        counts[input[i]] = counts[input[i]] + 1
    else:
        counts[input[i]] = 1

newinput = "r"*counts["r"]+"v"*counts["v"]+"b"*counts["b"]+"y"*counts["y"]+"o"*counts["o"]

total = 0
currencol = "r"

for i in range(len(newinput)):
    print(currencol, total)
    total += dist[(currencol, newinput[i])]
    currencol = colours[total % 6]
print(currencol, total)
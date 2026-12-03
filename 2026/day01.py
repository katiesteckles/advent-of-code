with open("2026/input01.txt", "r") as file:
    input = file.readlines()
    input = [line[:-1] for line in input]

def find_n_most_common(input,n):
    counts = {}
    for item in input:
        if item in counts:
            counts[item] = counts[item] + 1
        else:
            counts[item] = 1
    chart = []
    for i in range(n):
        chart.append([max(counts, key=lambda key: counts[key]),counts[max(counts, key=lambda key: counts[key])]])
        del counts[chart[-1][0]]
    return chart

top3 = find_n_most_common(input,3)

part1ans = int(top3[0][0]) * int(top3[1][0]) * int(top3[2][0])

# Part 2

def find_n_least_common(input,n):
    counts = {}
    for item in input:
        if item in counts:
            counts[item] = counts[item] + 1
        else:
            counts[item] = 1
    chart = []
    for i in range(n):
        chart.append([min(counts, key=lambda key: counts[key]),counts[min(counts, key=lambda key: counts[key])]])
        del counts[chart[-1][0]]
    return chart

bot3 = find_n_least_common(input,3)

part2ans = int(bot3[0][0]) * int(bot3[1][0]) * int(bot3[2][0])
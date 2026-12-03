with open("2025/day05.txt", "r") as file:
    input = file.readlines()
    input = [line[:-1].split('-') for line in input]

ranges = input[:input.index([''])]
availables = [item[0] for item in input[input.index([''])+1:]]

testranges = [['3','5'],['10','14'],['16','20'],['12','18']]
testavailables = ['1', '5', '8', '11', '17', '32']

def countem(availables, ranges):
    freshlist = []
    for item in availables:
        for range in ranges:
            if int(range[0]) <= int(item) <= int(range[1]):
                freshlist.append(item)
    print(freshlist)
    return len(set(freshlist))

countem(testavailables,testranges)
countem(availables, ranges)

# breadth = [min(min([int(i) for i in ranges[0]]), min([int(i) for i in ranges[1]])), max(max([int(i) for i in ranges[0]]), max([int(i) for i in ranges[1]]))]
# breadth[1]-breadth[0]

# Part 2
import copy

newtestranges = [['3','5'],['10','14'],['16','20'],['12','18'],['11','13']]
rangles = copy.deepcopy(ranges)

deadranges = []
trimmed = 0
for range1 in range(len(rangles)):
    for range2 in range(range1+1,len(rangles)):
        print(range1,range2)
        if range1 != range2:
            if int(rangles[range1][0]) <= int(rangles[range2][0]) <= int(rangles[range1][1]):
                if int(rangles[range1][0]) <= int(rangles[range2][1]) <= int(rangles[range1][1]): # if range2 is fully within range1
                    print(rangles[range1], rangles[range2])
                    deadranges.append(range2)
                    print('Range 2 is dead')
                else:
                    print(rangles[range1],rangles[range2])
                    rangles[range2][0] = str(int(rangles[range1][1])+1)  # cut off the first part of range2
                    print('Range 2 is now '+ str(rangles[range2]))
                    trimmed +=1
            if int(rangles[range1][0]) <= int(rangles[range2][1]) <= int(rangles[range1][1]):
                print(rangles[range1],rangles[range2])
                rangles[range2][1] = str(int(rangles[range1][0])-1)  # cut off the end part of range2
                print('Range 2 is now ' + str(rangles[range2]))
                trimmed +=1
            if int(rangles[range2][0]) <= int(rangles[range1][0]) <= int(rangles[range2][1]) and int(rangles[range2][0]) <= int(rangles[range1][1]) <= int(rangles[range2][1]): # if range1 is fully within range2
                print(rangles[range1],rangles[range2])
                deadranges.append(range1)
                print('Range 1 is dead')

print(str(trimmed)+ ' range(s) trimmed')
print(str(len(deadranges))+ ' range(s) removed entirely')


number = 0
for rangle in range(len(rangles)):
    if rangle not in deadranges:
        number += int(rangles[rangle][1])-int(rangles[rangle][0])+1

print(number)


# 264716607619137

# 329326941375596


import math as maths

with open("2026/input04.txt", "r") as file:
    input = file.readlines()
    input = [line[:-1] for line in input]

def count_commands(string):
    letters = set([letter for letter in string if letter != "?"])
    if len(letters) == 0 or len(letters) == 1:
        return 1
    loop_len = 2
    while loop_len < len(string):
        # chunk it off into sections of length loop_len
        chunks = []
        for i in range(maths.ceil(len(string)/loop_len)):
            chunks.append(string[i*loop_len:(i+1)*loop_len])
        #print(chunks)
        okloops = 0
        for j in range(loop_len):
            chunkj = set([chunk[j] for chunk in chunks[:-1] if chunk[j] != "?"])
            if len(chunks[-1]) > j:
                if chunks[-1][j] != "?":
                    chunkj.add(chunks[-1][j])
            #print(j, chunkj)
            if len(chunkj) == 0 or len(chunkj) == 1:
                okloops +=1
        if okloops == len(chunks[0]):
            #print(loop_len)
            return loop_len
        else:
            loop_len += 1
    return(len(string))


test5 = "o??v???y"
test1 = "?????"
test4 = "??bg?v??"
test1 = "???b???"


total_commands = 0
for line in input:
    total_commands += count_commands(line)

oneinput = "".join(input)

count_commands(oneinput)
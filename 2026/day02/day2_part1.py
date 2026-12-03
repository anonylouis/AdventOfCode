#!/usr/bin/python3

program = open('input.txt').readline()[:-1]

path = "roygbv"
path_index = {e : path.index(e) for e in path}

current = path_index[path[0]]
d = 0
for l in program :
    i = path_index[l]
    if i > current :
        d += i - current
    else : 
        d += 6 - (current - i)
    current = i

print(d)

#!/usr/bin/python3

program = open('input.txt').readline()[:-1]

path = "roygbv"
path_index = {e : path.index(e) for e in path}

current = path_index[path[0]]

program = {c : program.count(c) for c in path}
n = sum(program.values())
current = 0
total = 0
while n > 0:
    distances = [[path_index[c] - current, c] if path_index[c] > current else [(6 - current + path_index[c]), c] for c in path]
    distances = sorted(distances, key=lambda item: item[0], reverse=True)
    for d, c in distances :
        if program[c] > 0 :
            total += d
            program[c] -= 1
            current = path_index[c]
            break
    n -= 1

print(total)

#!/usr/bin/python3

def is_valid_sets(s) :
    return all([len(l) <= 1 for l in s])

total = 0
for line in open("input.txt") :
    n = 1
    while True :
        sets = [set(v for i, v in enumerate(line[:-1]) if v != "?" and (i % n) == idx) for idx in range(n)]
        if (is_valid_sets(sets)) :
            total += n
            break
        n += 1

print(total)

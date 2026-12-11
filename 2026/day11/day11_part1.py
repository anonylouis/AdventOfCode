#!/usr/bin/python3


acc = -2023
for line in open("input.txt") :
    elements = line.split()
    a, sign, b = elements[2:5]
    a = int(a) if a != "acc" else acc
    b = int(b) if b != "acc" else acc
    apply = True
    if len(elements) == 9 :
        c = int(elements[-1])
        cmp = elements[-2]
        if (cmp == "<" and acc >= c) or \
            (cmp == ">" and acc <= c) :
            apply = False
    if apply :
        if sign == "+" :
            acc = a + b
        else : 
            acc = a - b

print(acc)

#!/usr/bin/python3

barcode = "".join(line[:-1] for line in  open("input.txt"))
n = 1
while True :
    valid = True
    for idx in range(n) :
        if len(set(v for i, v in enumerate(barcode[:-1]) if v != "?" and (i % n) == idx)) > 1 :
            valid = False
            break
    if valid :
        break
    n += 1

print(n)

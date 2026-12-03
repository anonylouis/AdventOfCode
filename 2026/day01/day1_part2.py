#!/usr/bin/python3

f = open('input.txt')

d = {}
for line in f :
    n = int(line[:-1])
    if n in d :
        d[n] += 1
    else :
        d[n] = 1



d = sorted(d.items(), key=lambda item: item[1], reverse=True)

print(d[-1][0] * d[-2][0] * d[-3][0])
#!/usr/bin/python3

trees = []
for j, line in enumerate(open('input.txt').readlines()) :
    for i, e  in enumerate(line) :
        if e == '#' :
            trees.append([i, j])

n, m = max([t[0] for t in trees]), max([t[1] for t in trees])
max_square_len = max(n, m)
squares = 0
for tree in trees :
    top_lefts = set([t[0] - tree[0] for t in trees if t[1] == tree[1] and t[0] > tree[0]])
    bottom_rights = set([t[1] - tree[1] for t in trees if t[0] == tree[0] and t[1] > tree[1]])
    possibilites = top_lefts & bottom_rights
    for p in possibilites :
        if [tree[0] + p, tree[1] +  p] in trees :
            squares += 1

print(squares)
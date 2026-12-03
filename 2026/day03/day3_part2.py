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
    top_diagonals = [t for t in trees if t[0] >= tree[0] and t[1] < tree[1]]
    for top in top_diagonals :
        if [top[0] + (tree[1] - top[1]), top[1] + (top[0] - tree[0])] in trees and \
            [tree[0] + (tree[1] - top[1]), tree[1] + (top[0] - tree[0])] in trees :
            squares += 1

print(squares)
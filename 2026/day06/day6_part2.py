#!/usr/bin/python3
import math

def add_to_dict(d, k, v) :
    if k not in d :
        d[k] = set()
    d[k].add(v)

connections = {}

for line in open("input.txt") :
    light, connected_lights = line[:-1].split("-")
    light = int(light)
    connected_lights = map(int, connected_lights.split(","))
    for connected_light in connected_lights :
        add_to_dict(connections, connected_light, light)
        add_to_dict(connections, light, connected_light)

total_len = len(connections)
n = int(math.sqrt(total_len))
assert total_len == len(connections)

M = [[-1 for i in range(n)] for j in range(n)]
corners = [k for k, v in connections.items() if len(v) == 2]
borders = [k for k, v in connections.items() if len(v) == 3]
assert len(corners) == 4
assert len(borders) == 4 * (n - 2)

M[0][0] = corners[0]
M[0][1] = list(connections[M[0][0]])[0]

placed = [M[0][0], M[0][1]]

while len(placed) != total_len :
    for j in range(n) :
        for i in range(n) :
            if M[j][i] != -1 :
                continue
            possibilities = []
            if j != 0 and M[j - 1][i] != -1 :
                possibilities.append(connections[M[j - 1][i]])
            if j != (n - 1) and M[j + 1][i] != -1 :
                possibilities.append(connections[M[j + 1][i]])
            if i != 0 and M[j][i - 1] != -1 :
                possibilities.append(connections[M[j][i - 1]])
            if i != (n - 1) and M[j][i + 1] != -1 :
                possibilities.append(connections[M[j][i + 1]])
            if (len(possibilities)) == 0 :
                continue
            possibilities = set.intersection(*possibilities)
            for point in placed :
                if point in possibilities :
                    possibilities.remove(point)
            is_border = j == 0 or j == (n - 1) or i == 0 or i == (n - 1)
            is_corner = (j == 0 and i == 0) or (j == 0 and i == (n - 1)) or (j == (n - 1) and i == 0) or (j == (n - 1) and i == (n - 1))
            if is_corner :
                tmp = possibilities.copy()
                for p in possibilities :
                    if p not in corners :
                        tmp.remove(p)
                possibilities = tmp
            elif is_border :
                tmp = possibilities.copy()
                for p in possibilities :
                    if p not in borders :
                        tmp.remove(p)
                possibilities = tmp
            if len(possibilities) == 1 :
                M[j][i] = possibilities.pop()
                placed.append(M[j][i])

def get_transformed_coordinates(_M, _n) :
    i, j = 0, 0
    for j, line in enumerate(_M) :
        for i, v in enumerate(line) :
            if v == _n :
                return i + 20, -j + 66

transformed_ID = [get_transformed_coordinates(M, 1), get_transformed_coordinates(M, 2), get_transformed_coordinates(M, 3)]
real_ID = [(47,30), (29, 59), (56, 35)]

assert transformed_ID[0] == real_ID[0]
assert transformed_ID[1] == real_ID[1]
assert transformed_ID[2] == real_ID[2]

print(get_transformed_coordinates(M, 2026))

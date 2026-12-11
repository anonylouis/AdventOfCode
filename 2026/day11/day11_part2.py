#!/usr/bin/python3

lines = open("input.txt").readlines()

V = [[2026, 2027]]

for line in lines[::-1] :
    elements = line.split()
    a, sign, b = elements[2:5]

    new_V = []
    for bornes in V :
        if sign == "+" :
            b = int(b)
            new_bornes = [bornes[0] - b, bornes[1] - b]

        else :
            a = int(a)
            new_bornes = [a - (bornes[1] - 1), a - bornes[0] + 1]

        if len(elements) == 9 :
            c = int(elements[-1])
            cmp = elements[-2]
            if cmp == ">" and (new_bornes[1] - 1) > c :
                if new_bornes[0] > c :
                    new_V.append(new_bornes)
                else :
                    new_V.append([c + 1, new_bornes[1]])
            elif cmp == "<" and new_bornes[0] < c :
                if (new_bornes[1] - 1) < c :
                    new_V.append(new_bornes)
                else :
                    new_V.append([new_bornes[0], c])

            if cmp == ">" and bornes[0] <= c :
                if (bornes[1] - 1) <= c :
                    new_V.append(bornes)
                else :
                    new_V.append([bornes[0], c + 1])    
            elif cmp == "<" and (bornes[1] - 1) >= c :
                if bornes[0] >= c :
                    new_V.append(bornes)
                else :
                    new_V.append([c, bornes[1]])       
        else :
            new_V.append(new_bornes)
    V = new_V
    V.sort()
    loop = True
    while loop :
        loop = False
        for i in range(1, len(V)) :
            if V[i - 1][1] >= V[i][0] :
                V = V[: i - 1] + [[V[i - 1][0], max(V[i - 1][1], V[i][1])]] + V[i + 1:]
                loop = True
                break

print(sum([b - a for a, b in V]))

#!/usr/bin/python3
from itertools import product

def push_number(n, A) :
    return n * 10 + A

def mul_number(n, A) :
    return n * A

def div_number(n, A) :
    return n // A

def replace(n, A, B) :
    return int(str(n).replace(A, B))

def oct_number(n) :
    return int(oct(n)[2:])

def bksp_number(n) :
    return n // 10

instructions = []
for instruction in open("input.txt").readline().split() :
    instruction = instruction[1:-1]
    if instruction[0] == "*" :
        A = int(instruction[1:])
        instructions.append(lambda n, A = A : mul_number(n, A))
    elif instruction[0] == "/" :
        A = int(instruction[1:])
        instructions.append(lambda n, A = A : div_number(n, A))
    elif "->" in instruction :
        A, B = instruction.split("->")
        instructions.append(lambda n, A = A, B = B: replace(n, A, B))
    elif instruction == "oct" :
        instructions.append(lambda n : oct_number(n))
    elif instruction == "bksp" :
        instructions.append(lambda n : bksp_number(n))
    else :
        A = int(instruction)
        instructions.append(lambda n, A = A : push_number(n, A))

visited = set()
to_visit = [0]

while len(to_visit) != 0 :
    n = to_visit.pop()
    visited.add(n)
    for op in instructions :
        tmp = op(n)
        if tmp in visited or tmp > 9999 :
            continue
        to_visit.append(tmp)

print(sum(visited))

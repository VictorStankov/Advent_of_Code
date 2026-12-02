from math import prod


def solution(lines):
    solutions_dict = {}

    for line in lines:
        id = int(line)

        solutions_dict[id] = solutions_dict.get(id, 0) + 1

    top_3 = sorted(solutions_dict.items(), key=lambda x: x[1], reverse=True)[:3]

    result = prod([x[0] for x in top_3])
    return result

with open('../input.txt') as file:
    lines = file.readlines()
    print(solution(lines))
def solution(inp):
    formatted_input = inp.translate(str.maketrans({"r": "1", "o": "2", "y": "3", "g": "4", "b": "5", "v": "6"}))

    instructions = set(formatted_input)
    leftover_instructions = {int(i): formatted_input.count(i) for i in instructions}

    current_num = 1
    distance = 0
    while max(leftover_instructions.values()) != 0:
        # Fast track full loops
        if leftover_instructions.get(current_num, 0) > 0:
            leftover_instructions[current_num] -= 1
            distance += 6
            continue

        # Check highest distance to next instruction
        for i in range(5, 0, -1):
            temp_num = (current_num + i - 1) % 6 + 1

            if leftover_instructions.get(temp_num, 0) > 0:
                leftover_instructions[temp_num] -= 1
                current_num = temp_num
                distance += i
                break

    return distance

with open("../input.txt") as file:
    inp = file.readline()
    print(solution(inp))

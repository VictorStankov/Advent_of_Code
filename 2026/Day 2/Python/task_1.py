def solution(inp):
    formatted_input = inp.translate(str.maketrans({"r": "1", "o": "2", "y": "3", "g": "4", "b": "5", "v": "6"}))

    current_num = 1
    distance = 0
    for i in formatted_input:
        abs_distance = abs(int(i) - current_num)

        # Handle path loop-over
        if int(i) < current_num:
            abs_distance = abs(abs_distance - 6)

        distance += abs_distance or 6  # Handle case where letter is the same as the previous one

        current_num = int(i)
    return distance

with open("../input.txt") as file:
    inp = file.readline()
    print(solution(inp))

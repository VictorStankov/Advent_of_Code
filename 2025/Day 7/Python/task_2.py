def solution(lines):
    beam_dict = {lines[0].find('S'): 1}

    for line in lines:
        line_splitters = [i for i, _ in enumerate(line) if _ == '^']

        for splitter_idx in line_splitters:
            if splitter_idx in beam_dict.keys():
                beam_dict[splitter_idx - 1] = beam_dict.get(splitter_idx - 1, 0) + beam_dict.get(splitter_idx)
                beam_dict[splitter_idx + 1] = beam_dict.get(splitter_idx + 1, 0) + beam_dict.get(splitter_idx)

                beam_dict.pop(splitter_idx)

    return sum(beam_dict.values())


if __name__ == '__main__':
    with open('../input.txt') as file:
        lines = file.readlines()
    print(solution(lines))

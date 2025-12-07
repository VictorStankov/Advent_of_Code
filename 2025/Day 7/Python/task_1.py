def solution(lines):
    beam_indexes = {lines[0].find('S')}
    result = 0

    for line in lines:
        line_splitters = [i for i, _ in enumerate(line) if _ == '^']

        for splitter_idx in line_splitters:
            if splitter_idx in beam_indexes:
                beam_indexes = beam_indexes.union([splitter_idx - 1, splitter_idx + 1])
                beam_indexes.remove(splitter_idx)
                result += 1

    return result


if __name__ == '__main__':
    with open('../input.txt') as file:
        lines = file.readlines()
    print(solution(lines))

def solution(lines):
    points = [tuple(map(lambda x: int(x), line.strip().split(','))) for line in lines]
    areas = {}

    for i in range(len(points)):
        for j in range(i + 1, len(points)):
            point_i = points[i]
            point_j = points[j]

            areas[(i, j)] = (abs(point_i[0] - point_j[0]) + 1) * (abs(point_i[1] - point_j[1]) + 1)

    largest_rect = sorted(areas, key=lambda x: areas[x], reverse=True)[0]

    return areas[largest_rect]


if __name__ == '__main__':
    with open('../input.txt') as file:
        lines = file.readlines()
    print(solution(lines))

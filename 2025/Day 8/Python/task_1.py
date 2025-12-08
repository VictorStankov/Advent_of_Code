from math import prod


def solution(lines):
    junc_boxes = [tuple(map(lambda x: int(x), line.strip().split(','))) for line in lines]

    distances = {}

    for i in range(len(junc_boxes)):
        for j in range(i + 1, len(junc_boxes)):
            jb_i = junc_boxes[i]
            jb_j = junc_boxes[j]

            distances[(i, j)] = pow((jb_j[0] - jb_i[0]) ** 2 + (jb_i[1] - jb_j[1]) ** 2 + (jb_i[2] - jb_j[2]) ** 2,
                                    1 / 2)

    closest_nodes = sorted(distances, key=lambda x: distances[x])[:1000]
    node_connections = [[x] for x in range(len(junc_boxes))]

    for pair in closest_nodes:
        conn_idx_1 = conn_idx_2 = None

        for n, connection in enumerate(node_connections):
            if not conn_idx_1 and pair[0] in connection:
                conn_idx_1 = n
            if not conn_idx_2 and pair[1] in connection:
                conn_idx_2 = n

            if conn_idx_1 and conn_idx_2:
                break

        if conn_idx_1 != conn_idx_2:
            node_connections[conn_idx_1].extend(node_connections[conn_idx_2])
            node_connections.pop(conn_idx_2)

    largest_circuits = sorted([len(x) for x in node_connections], reverse=True)[:3]

    return prod(largest_circuits)


if __name__ == "__main__":
    with open("../input.txt") as file:
        lines = file.readlines()
    print(solution(lines))

import networkx as nx
from itertools import combinations

INFOS = {}
# FORMAT: lettre -> (longeur, start, end)
# Ex: "T" -> [(4, "E", "S"), (6, "E", "W"), (8, "E", "N"), (6, "N", "S"), (4, "W", "N"), (4, "W", "S")]
# "E": East, "S": South, "W": West, "N": North
NBR_GRIDS = {}
GRIDS = {}
N = 0

def import_data(file):
    with open(file, "r") as f:
        return f.read().splitlines()

def init_graphs(file):
    global INFOS
    global NBR_GRIDS
    global N
    index = [i for i in range (len(file)) if "Room" in file[i]]
    for i in index:
        letter = file[i].split("\"")[1]
        INFOS[letter] = [{} for _ in range (9)]
        N = len(file[i + 2])
        grid = file[i + N + 3: i + 2*N + 3]
        GRIDS[letter] = grid
        NBR_GRIDS[letter] = file[i + 2: i + N + 2]
        sides = {
            "N": (0, N // 2),
            "W": (N // 2, 0),
            "S": (N - 1, N // 2),
            "E": (N // 2, N - 1)
        }
        G = create_graph(grid)
        couples = list(combinations(["N", "W", "S", "E"], 2))
        for couple in couples:
            try:
                path = nx.shortest_path(G, source=sides[couple[0]], target=sides[couple[1]])
                INFOS[letter][0][(couple[0], couple[1])] = len(path) - 1
                INFOS[letter][0][(couple[1], couple[0])] = len(path) - 1
            except nx.NetworkXNoPath: pass

def create_graph(grid, start_i = 0, start_j = 0):
    G = nx.Graph()
    visited = []
    for i in range (len(grid)):
        for j in range (len(grid[0])):
            if (i, j) in visited or grid[i][j] != ".": continue
            voisins = voisinage(grid, i, j)
            if not voisins:
                G.add_node((start_i * N + i, start_j * N + j))
                continue
            for voisin in voisins:
                if voisin in visited: continue
                G.add_edge((start_i * N + i, start_j * N + j), (start_i * N + voisin[0], start_j * N + voisin[1]))
    return G

def voisinage(grid, i, j):
    voisins = []
    if j > 0 and grid[i][j - 1] == ".": voisins.append((i, j - 1))
    if i < len(grid) - 1 and grid[i + 1][j] == ".": voisins.append((i + 1, j))
    if j < len(grid[0]) - 1 and grid[i][j + 1] == ".": voisins.append((i, j + 1))
    if i > 0 and grid[i - 1][j] == ".": voisins.append((i - 1, j))
    return voisins

def compute_levels(k, iter, L, start, end, infos):
    if iter == k: return infos[L][k][(start, end)]
    for letter in NBR_GRIDS:
        infos[letter].append({})
        sub_G = generate_abstract_graph(letter, iter, infos)
        for d1, d2 in combinations(["N", "S", "E", "W"], 2):
            source_node = get_outer_door(d1)
            target_node = get_outer_door(d2)
            try:
                dist = nx.shortest_path_length(sub_G, source=source_node, target=target_node, weight="weight")
                infos[letter][iter + 1][(d1, d2)] = dist
                infos[letter][iter + 1][(d2, d1)] = dist
            except nx.NetworkXNoPath: pass
    return compute_levels(k, iter + 1, L, start, end, infos)

def generate_abstract_graph(L, iter, infos):
    G = nx.Graph()
    for i in range (N):
        for j in range (N):
            num = NBR_GRIDS[L][i][j]
            for path in infos[num][iter]: G.add_edge((i, j, path[0]), (i, j, path[1]), weight=infos[num][iter][path])
            if j < N - 1: G.add_edge((i, j, "E"), (i, j + 1, "W"), weight=1)
            if i < N - 1: G.add_edge((i, j, "S"), (i + 1, j, "N"), weight=1)
    return G

def get_outer_door(L):
    return {
        "N": (0, N // 2, "N"),
        "S": (N - 1, N // 2, "S"),
        "E": (N // 2, N - 1, "E"),
        "W": (N // 2, 0, "W"),
    }[L]

def process(file):
    init_graphs(file)
    print(compute_levels(9, 0, "T", "W", "E", INFOS))

def main():
    file = import_data("data.txt")
    process(file)

if __name__ == "__main__": main()
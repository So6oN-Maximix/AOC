import numpy as np

symbols = {
    (0, 1): "L",
    (0, 2): "|",
    (0, 3): "J",
    (1, 2): "F",
    (1, 3): "-",
    (2, 3): "7"
}

symbol_constraints = {
    "F": [1, -1, -1, 1],
    "7": [1, 1, -1, -1],
    "J": [-1, 1, 1, -1],
    "L": [-1, -1, 1, 1],
    "-": [-1, 1, -1, 1],
    "|": [1, -1, 1, -1],
    "#": [-1, -1, -1, -1],
    ".": [0, 0, 0, 0]
}

symbol_time = {
    "F": 5,
    "7": 7,
    "J": 13,
    "L": 11,
    "-": 3,
    "|": 2,
    "#": 0,
    ".": 0
}

GROUPS = []
AFFECTATION = {}

def import_data(file_name):
    with open(file_name, "r") as f:
        return np.array([[s for s in line.strip()] for line in f if line.strip()])

def init_group(file):
    global GROUPS
    global AFFECTATION
    GROUPS = []
    AFFECTATION = {}
    for i in range (len(file)):
        for j in range (len(file[0])):
            if file[i, j] == "#": continue
            if file[i, j] in "-7":
                if file[i, j - 1] in "FL-.":
                    AFFECTATION[(i, j)] = AFFECTATION[(i, j - 1)]
                    GROUPS[AFFECTATION[(i, j - 1)]].append((i, j))
            if file[i, j] in "|L":
                if file[i - 1, j] in "F7|.":
                    AFFECTATION[(i, j)] = AFFECTATION[(i - 1, j)]
                    GROUPS[AFFECTATION[(i - 1, j)]].append((i, j))
            if file[i, j] == ".":
                if file[i, j - 1] in "FL-":
                    AFFECTATION[(i, j)] = AFFECTATION[(i, j - 1)]
                    GROUPS[AFFECTATION[(i, j - 1)]].append((i, j))
                elif file[i - 1, j] in "F7|":
                    AFFECTATION[(i, j)] = AFFECTATION[(i - 1, j)]
                    GROUPS[AFFECTATION[(i - 1, j)]].append((i, j))
            if file[i, j] == "J":
                if file[i, j - 1] in "FL-.":
                    AFFECTATION[(i, j)] = AFFECTATION[(i, j - 1)]
                    GROUPS[AFFECTATION[(i, j - 1)]].append((i, j))
                    if file[i - 1, j] in "F7|.":
                        index_to_delete = AFFECTATION[(i - 1, j)]
                        GROUPS[AFFECTATION[(i, j - 1)]].extend(GROUPS[index_to_delete])
                        deleted_group = GROUPS.pop(index_to_delete)
                        for elem in deleted_group: AFFECTATION[elem] = AFFECTATION[(i, j - 1)]
                        for index in AFFECTATION:
                            if AFFECTATION[index] > index_to_delete: AFFECTATION[index] -= 1
            if (i, j) not in AFFECTATION:
                AFFECTATION[(i, j)] = len(GROUPS)
                GROUPS.append([(i, j)])

def get_symbol(file, i, j):
    constraints = get_constraints(file, i, j)
    transform = transform_constraints(constraints)
    index = tuple(i for i, val in enumerate(transform) if val > 0)
    return symbols[index] if len(index) == 2 else None

def transform_constraints(constraints):
    transform = constraints.copy()
    if transform.count(-1) == 2:
        for i in range(len(transform)): transform[i] = 0 if transform[i] == -1 else 1
    return transform

def get_constraints(file, i, j):
    constraints = [0, 0, 0, 0] # 1 => Obligation, 0 => Pas d'info, -1 => Interdiction // [Haut, Droite, Bas, Gauche]
    voisinage = voisins(file, i, j)
    for k in range (len(voisinage)):
        if voisinage[k] is None:
            constraints[k] = -1
            continue
        constraint = symbol_constraints[voisinage[k][0]][k]
        if constraint == 0 and len(GROUPS) > 0 and AFFECTATION[(i, j)] == AFFECTATION[(voisinage[k][1], voisinage[k][2])]: constraints[k] = -1
        else: constraints[k] = constraint
    return constraints

def voisins(file, i, j):
    voisinage = [None, None, None, None]
    if i > 0: voisinage[0] = (str(file[i - 1, j]), i - 1, j)
    if j < len(file[0]) - 1: voisinage[1] = (str(file[i, j + 1]), i, j + 1)
    if i < len(file) - 1: voisinage[2] = (str(file[i + 1, j]), i + 1, j)
    if j > 0: voisinage[3] = (str(file[i, j - 1]), i, j - 1)
    return voisinage

def process(file):
    if (file == ".").sum() == 0: return file
    new_grid = np.ones((len(file), len(file[0])))
    while is_different(file, new_grid):
        new_grid = file.copy()
        for i in range (len(file)):
            for j in range (len(file[0])):
                if file[i, j] != ".": continue
                symbol = get_symbol(file, i, j)
                if symbol: file[i, j] = symbol
    init_group(file)
    return process(file)

def is_different(A, B):
    for i in range (len(A)):
        for j in range (len(A[0])):
            if A[i, j] != B[i, j]: return True
    return False

def compute_time(file):
    array = file.flatten()
    return sum(map(lambda x: symbol_time[x[1]] * (1 + x[0] // len(file[0]) + x[0] % (len(file[0])) * 1000), enumerate(array)))

def main():
    file = import_data("data.txt")
    end = process(file)
    print(end)
    print(compute_time(end))

if __name__ == "__main__": main()
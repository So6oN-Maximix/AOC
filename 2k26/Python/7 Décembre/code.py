import numpy as np

def import_data(file_name):
    with open(file_name, "r") as f:
        return [line.strip() for line in f if line.strip()]

def process(file):
    noeuds = set()
    for line in file:
        elems = line.split(" ")
        noeuds.add(elems[0])
        if "from" in line:
            noeuds.add(elems[-1])
        elif "is between" in line:
            noeuds.add(elems[3])
            noeuds.add(elems[-1])

    idx = {n: i for i, n in enumerate(sorted(noeuds))}
    M = np.zeros((len(file), len(noeuds)))
    bx = np.zeros(len(file))
    by = np.zeros(len(file))

    for row, line in enumerate(file):
        elems = line.split(" ")
        cible = elems[0]

        if "is at" in line:
            x, y = map(int, elems[-1].split(","))
            M[row, idx[cible]] = 1
            bx[row], by[row] = x, y
        elif "from" in line:
            source = elems[-1]
            dx, dy = map(int, elems[2].split(","))
            M[row, idx[cible]] = 1
            M[row, idx[source]] = -1
            bx[row], by[row] = dx, dy
        elif "is between" in line:
            a, b = elems[3], elems[-1]
            M[row, idx[cible]] = 2
            M[row, idx[a]] = -1
            M[row, idx[b]] = -1

    sol_x, _, _, _ = np.linalg.lstsq(M, bx, rcond=None)
    sol_y, _, _, _ = np.linalg.lstsq(M, by, rcond=None)

    print("SHOVEL :", (round(sol_x[idx["SHOVEL"]]), round(sol_y[idx["SHOVEL"]])))
    print("X :", (round(sol_x[idx["X"]]), round(sol_y[idx["X"]])))

def main():
    file = import_data("data.txt")
    process(file)

if __name__ == "__main__": main()
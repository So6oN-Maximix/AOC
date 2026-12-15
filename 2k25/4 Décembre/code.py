def import_data(file):
    with open(file, "r") as f: return f.read().splitlines()

def voisinage(file, i, j):
    voisins = []
    if i > 0:
        if file[i - 1][j] == "@": voisins.append((i - 1, j))
        if j > 0 and file[i - 1][j - 1] == "@": voisins.append((i - 1, j - 1))
        if j < len(file[0]) - 1 and file[i - 1][j + 1] == "@": voisins.append((i - 1, j + 1))
    if i < len(file) - 1:
        if file[i + 1][j] == "@": voisins.append((i + 1, j))
        if j > 0 and file[i + 1][j - 1] == "@": voisins.append((i + 1, j - 1))
        if j < len(file[0]) - 1 and file[i + 1][j + 1] == "@": voisins.append((i + 1, j + 1))
    if j > 0 and file[i][j - 1] == "@": voisins.append((i, j - 1))
    if j < len(file[0]) - 1 and file[i][j + 1] == "@": voisins.append((i, j + 1))
    return voisins

def equals(A, B):
    assert len(A) == len(B) and len(A[0]) == len(B[0])
    for i in range (len(A)):
        for j in range (len(A[0])):
            if A[i][j] != B[i][j]: return False
    return True

def process(file, new_file, total, iter):
    if equals(file, new_file): return total
    new_file = file.copy()
    to_change = []
    for i in range (len(new_file)):
        for j in range (len(new_file[0])):
            if new_file[i][j] != "@": continue
            voisins = voisinage(file, i, j)
            if len(voisins) < 4: to_change.append((i, j))
    for index in to_change: new_file[index[0]] = new_file[index[0]][:index[1]] + "." + new_file[index[0]][index[1] + 1:]
    return process(new_file, file, total + len(to_change), iter + 1)

def main():
    file = import_data("data.txt")
    print(process(file, [["" for _ in range (len(file[0]))] for _ in range (len(file))], 0, 0))

if __name__ == "__main__": main()
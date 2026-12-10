from math import ceil, sqrt

def import_data(file_name):
    with open(file_name, "r") as f:
        return [line.strip().split(": ")[1] for line in f if line.strip()]

def get_n(k, seed): return ceil((sqrt(1 + 8 * (k - len(seed))) - 1) / 2)
def get_boucle_pos(k, seed):
    n = get_n(k, seed)
    last_of_n = n * (n + 1) // 2 + len(seed)
    return n, n - 1 + k - last_of_n # n = n_ième boucle dans laquelle la lettre en position k est générée // t = position de k relativement à la boucle n

def get_letter(k, seed): # k = position (réelle) dans le string complet (1, 2, ... et pas 0, 1, ...)
    while k > len(seed):
        n, t = get_boucle_pos(k, seed)
        k = 2 * n - t - 1
    return seed[k - 1]

def process(file):
    start, length = int(file[1]) + 100000000000000, int(file[2])
    print("".join([get_letter(start + i, file[0]) for i in range (length)]))

def main():
    file = import_data("data.txt")
    process(file)

if __name__ == "__main__": main()
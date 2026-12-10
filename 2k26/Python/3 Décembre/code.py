def import_data(file_name):
    with open(file_name, "r") as f: file = f.read().split()
    return file

def compute_corners(file, i, j, size):
    corners = []
    for k in range (size - 1): corners.append([(i, j + k), (i + k, j + size - 1), (i + size - 1 - k, j), (i + size - 1, j + size - 1 - k)])
    return corners

def is_square_here(file, i, j, size):
    if i + size > len(file) or j + size > len(file) : return False
    count = 0
    for corner in compute_corners(file, i, j, size):
        if file[corner[0][0]][corner[0][1]] == "#" and file[corner[1][0]][corner[1][1]] == "#" and file[corner[2][0]][corner[2][1]] == "#" and file[corner[3][0]][corner[3][1]] == "#": count += 1
    return count

def process(file):
    size = 2
    count = 0
    size_max = min(len(file), len(file[0]))
    while size <= size_max:
        for i in range (len(file)):
            for j in range (len(file[0])): count += is_square_here(file, i, j, size)
        size += 1
    return count

def main():
    file = import_data("data.txt")
    print(process(file))

if __name__ == "__main__": main()
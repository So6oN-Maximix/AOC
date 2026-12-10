from sys import argv

def import_data(file_name):
    with open(file_name, "r") as f: file = f.read()
    return file

def get_distance(pattern, start, end):
    if start == end: return len(pattern)
    return (pattern.index(end) - pattern.index(start)) % len(pattern)

def process(file):
    pattern = "rvbgyo"
    distance = 0
    count_elems = {}
    for lamp in file:
        if lamp not in count_elems: count_elems[lamp] = 1
        else: count_elems[lamp] += 1
    step = 0
    for i in range (len(pattern)):
        if pattern[i] not in count_elems.keys(): step += 1
        else:
            distance += 6 * (count_elems[pattern[i]] - 1)
            if pattern[i] == "r": distance += 6
            else: distance += 5 - step
            step = 0
    return distance

def main():
    file = import_data(argv[1])
    print(process(file))

if __name__ == "__main__": main()
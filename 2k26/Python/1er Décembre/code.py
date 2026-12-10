from sys import argv

def import_data(file_name):
    with open(file_name, "r") as f: file = [int(i) for i in f.read().split("\n")]
    return file

def process(file):
    most_ids = {}
    for id in file:
        if id in most_ids: most_ids[id] += 1
        else: most_ids[id] = 0
    mins = []
    for _ in range(3):
        minimum = min(most_ids, key=most_ids.get)
        mins.append(minimum)
        del most_ids[minimum]
    return mins

def main():
    file = import_data(argv[1])
    mins = process(file)
    print(mins[0] * mins[1] * mins[2])

if __name__ == "__main__": main()
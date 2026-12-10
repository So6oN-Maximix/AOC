import re

def import_file(file):
    with open(file, "r") as f: return f.read().split(",")

def process(file):
    score = 0
    for interval in file:
        interval = interval.replace("\n", "")
        x, y = list(map(int, interval.split("-")))
        for i in range (x, y + 1, 1):
            j = str(i)
            if j in (j + j)[1: -1]: score += i

    print(score)

def main():
    file = import_file("data.txt")
    process(file)

if __name__ == "__main__": main()
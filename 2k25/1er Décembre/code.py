def import_file(file):
    with open(file, "r") as f: return f.read().splitlines()

def process(file):
    dial = 50
    password = 0
    for action in file:
        step = -1 if action[0] == "L" else 1
        dist = int(action[1:])
        for _ in range(dist):
            dial = (dial + step) % 100
            if dial == 0: password += 1
    print(password)

def main():
    file = import_file("data.txt")
    process(file)

if __name__ == "__main__": main()
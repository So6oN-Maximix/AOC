from itertools import combinations

def import_data(file):
    with open(file, "r") as f: return f.read().splitlines()

def get_volt(bank):
    to_drop = len(bank) - 12
    stack = []
    for digit in bank:
        while to_drop and stack and stack[-1] < digit:
            stack.pop()
            to_drop -= 1
        stack.append(digit)
    return int("".join(stack[:12]))

def process(file): print(sum(get_volt(bank) for bank in file))

def main():
    file = import_data("data.txt")
    process(file)

if __name__ == "__main__": main()
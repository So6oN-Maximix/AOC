def import_data(file_name):
    with open(file_name, "r") as f: file = f.read().split("\n")
    return file

def get_score(barcode: str) -> int:
    n = len(barcode)
    for p in range(1, n + 1):
        valid = True
        for r in range(p):
            known = {c for c in barcode[r::p] if c != "?"}
            if len(known) > 1:
                valid = False
                break
        if valid:
            return p
    return n

def main():
    file = import_data("data.txt")
    print(get_score("".join(file)))

if __name__ == "__main__": main()
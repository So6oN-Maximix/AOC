from itertools import product
from collections import deque

def import_data(file_name):
    with open(file_name, "r") as f: file = [btn[1:-1] for btn in f.read().split(" ")]
    return file

def modify_display(display, btn):
    if btn == "bksp":
        if len(display) <= 1: return 0
        return display[:-1]
    elif btn == "oct":
        nbr = oct(int(display))[2:]
        if len(nbr) <= 4: return nbr
        return display
    elif "->" in btn:
        elems = btn.split("->")
        nbr = display.replace(elems[0], elems[1])
        if len(nbr) <= 4: return nbr
        return display
    elif "/" in btn:
        nbr = str(int(display) // int(btn.split("/")[1]))
        if len(nbr) <= 4: return nbr
        return display
    elif "*" in btn:
        nbr = str(int(display) * int(btn.split("*")[1]))
        if len(nbr) <= 4: return nbr
        return display
    else:
        if len(display) <= 3: return display + btn
        return display

def process2(file):
    visits = {0}
    to_explore = deque(["0"])
    while to_explore:
        display = to_explore.popleft()
        for btn in file:
            new_display = str(modify_display(display, btn))
            val = int(new_display)
            if val not in visits:
                visits.add(val)
                to_explore.append(new_display)
    return sum(visits)
    
def main():
    file = import_data("data.txt")
    print(process2(file))

if __name__ == "__main__": main()
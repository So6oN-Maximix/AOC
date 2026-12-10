import heapq
from collections import deque

def import_data(file_name):
    with open(file_name, "r") as f:
        data = [[]]
        for line in f:
            if not line.strip():
                data.append([])
                continue
            data[-1].append(line.strip())
    return data

def solve_grid(grid):
    rows = len(grid)
    cols = len(grid[0])
    
    robots = []
    shelters = []
    walls = set()

    for r in range(rows):
        for c in range(cols):
            ch = grid[r][c]
            pos = r * cols + c
            if ch == "#": walls.add(pos)
            elif ch == "@": robots.append(pos)
            elif ch == "S": shelters.append(pos)

    dist = {}
    q = deque()
    for s in shelters:
        dist[s] = 0
        q.append(s)

    dirs = (-cols, cols, -1, 1)
    while q:
        curr = q.popleft()
        d = dist[curr] + 1
        for d_pos in dirs:
            nxt = curr + d_pos
            if nxt not in walls and nxt not in dist:
                dist[nxt] = d
                q.append(nxt)

    moves = [{}, {}, {}, {}]
    for pos in dist:
        for i, d_pos in enumerate(dirs):
            nxt = pos + d_pos
            moves[i][pos] = nxt if nxt not in walls else pos

    start_state = tuple(sorted(robots))
    h_start = max(dist[p] for p in start_state)
    
    pq = [(h_start, 0, start_state)]
    best_g = {start_state: 0}

    while pq:
        f, g, state = heapq.heappop(pq)
        if f == g: return g
        if g > best_g.get(state, float("inf")): continue

        ng = g + 1
        for move_dir in moves:
            nxt_state = tuple(sorted(move_dir[p] for p in state))
            if ng < best_g.get(nxt_state, float("inf")):
                best_g[nxt_state] = ng
                h = max(dist[p] for p in nxt_state)
                heapq.heappush(pq, (ng + h, ng, nxt_state))

    return 0

def process(file):
    total = 1
    for grid in file:
        res = solve_grid(grid)
        print(f"Grille : {res}")
        total *= res
    print(f"Total : {total}")

def main():
    file = import_data("data.txt")
    process(file)

if __name__ == "__main__":
    main()
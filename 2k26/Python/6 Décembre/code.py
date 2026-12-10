import networkx as nx

def import_data(file_name):
    with open(file_name, "r") as f:
        return [line.strip() for line in f if line.strip()]

def trouver_positions_grille(G):
    coin = next(n for n in G.nodes() if G.degree(n) == 2)
    pos = {coin: (0, 0)}
    occupes = {(0, 0)}

    v_horiz, v_vert = list(G.neighbors(coin))

    curr, prev = v_horiz, coin
    x = 1
    while True:
        pos[curr] = (x, 0)
        occupes.add((x, 0))
        if G.degree(curr) == 2: break
        suivant = next(v for v in G.neighbors(curr) if v != prev and G.degree(v) <= 3)
        prev, curr = curr, suivant
        x += 1

    curr, prev = v_vert, coin
    y = 1
    while True:
        pos[curr] = (0, y)
        occupes.add((0, y))
        if G.degree(curr) == 2:
            break
        suivant = next(v for v in G.neighbors(curr) if v != prev and G.degree(v) <= 3)
        prev, curr = curr, suivant
        y += 1

    total = len(G.nodes())
    while len(pos) < total:
        for n in G.nodes():
            if n in pos:
                continue
            voisins_places = [v for v in G.neighbors(n) if v in pos]
            if len(voisins_places) >= 2:
                (x1, y1), (x2, y2) = pos[voisins_places[0]], pos[voisins_places[1]]
                for cand in [(x1, y2), (x2, y1)]:
                    if cand not in occupes:
                        pos[n] = cand
                        occupes.add(cand)
                        break

    return pos

def appliquer_transformation(pos_grille, pos_fixes):
    (u1, v1), (u2, v2), (u3, v3) = pos_grille["1"], pos_grille["2"], pos_grille["3"]
    (x1, y1), (x2, y2), (x3, y3) = pos_fixes["1"], pos_fixes["2"], pos_fixes["3"]

    du2, dv2 = u2 - u1, v2 - v1
    du3, dv3 = u3 - u1, v3 - v1
    dx2, dy2 = x2 - x1, y2 - y1
    dx3, dy3 = x3 - x1, y3 - y1

    det = du2 * dv3 - du3 * dv2
    a = (dx2 * dv3 - dx3 * dv2) / det
    b = (du2 * dx3 - du3 * dx2) / det
    c = (dy2 * dv3 - dy3 * dv2) / det
    d = (du2 * dy3 - du3 * dy2) / det

    pos_finales = {}
    for noeud, (u, v) in pos_grille.items():
        du, dv = u - u1, v - v1
        x = round(x1 + a * du + b * dv)
        y = round(y1 + c * du + d * dv)
        pos_finales[noeud] = (x, y)

    return pos_finales

def process(file):
    G = nx.Graph()
    for links in file:
        center, others = links.split("-")
        for node in others.split(","):
            G.add_edge(center, node)

    pos_fixes = {
        "1": (47, 30),
        "2": (29, 59),
        "3": (56, 35)
    }

    pos_grille = trouver_positions_grille(G)
    pos = appliquer_transformation(pos_grille, pos_fixes)
    print("Position de 2026 :", pos["2026"])

def main():
    file = import_data("data.txt")
    process(file)

if __name__ == "__main__":main()
import os
import time
from multiprocessing import Pool
import numpy as np
from numba import njit

CIBLE = 2026
LIMITE = 1_000_000
CODES = {"<": 0, "<=": 1, ">": 2, ">=": 3, "==": 4, "!=": 5}

def lire(lignes):
    """Une ligne -> (inverse, c, type, op, k, mod), en partant de la fin."""
    prog = []
    for ligne in lignes:
        if not ligne.strip():
            continue
        op_part, _, cond = ligne.partition(" if ")
        expr = op_part.split(" = ")[1]
        inverse = not expr.startswith("acc + ")
        c = int(expr.split(" - ")[0] if inverse else expr.split(" + ")[1])
        p = cond.split()
        if not p:
            test = (0, 0, 0, 0)
        elif len(p) == 3:
            test = (1, CODES[p[1]], int(p[2]), 0)
        elif len(p) == 5 and p[1] == "%":
            test = (2, CODES[p[3]], int(p[4]), int(p[2]))
        else:
            raise ValueError(f"condition non gérée : {cond}")
        prog.append((int(inverse), c) + test)
    assert CIBLE + sum(abs(l[1]) for l in prog) < 2**62, "constantes trop grandes"
    return np.array(prog[::-1], dtype=np.int64).reshape(-1, 6)

@njit(cache=True)
def vrai(x, typ, op, k, mod):
    if typ == 0:
        return True
    if typ == 2:
        x = x % mod
    if op == 0: return x < k
    if op == 1: return x <= k
    if op == 2: return x > k
    if op == 3: return x >= k
    if op == 4: return x == k
    return x != k

@njit(cache=True)
def etape(S, inverse, c, typ, op, k, mod):
    """Antécédents de S (trié) par une ligne, triés et sans doublons."""
    n = len(S)
    out = np.empty(n if typ == 0 else 2 * n, np.int64)
    i = j = m = 0
    fin = np.iinfo(np.int64).max
    while True:
        a = b = fin
        while i < n:  # prochain antécédent par la branche exécutée
            v = c - S[n - 1 - i] if inverse else S[i] - c
            if vrai(v, typ, op, k, mod):
                a = v
                break
            i += 1
        if typ != 0:
            while j < n:  # prochaine valeur laissée inchangée
                if not vrai(S[j], typ, op, k, mod):
                    b = S[j]
                    break
                j += 1
        v = min(a, b)
        if v == fin:
            return out[:m]
        out[m] = v
        m += 1
        if a == v: i += 1
        if b == v: j += 1

def compter(tache):
    """Parcours en profondeur : les antécédents de morceaux disjoints
    sont disjoints, on peut donc additionner leurs nombres."""
    prog, debut, S = tache
    total = 0
    pile = [(debut, S)]
    while pile:
        i, S = pile.pop()
        while i < len(prog) and 0 < len(S) <= LIMITE:
            S = etape(S, *prog[i]).copy()
            i += 1
        if i == len(prog) or len(S) == 0:
            total += len(S)
        else:
            moitie = len(S) // 2
            pile.append((i, S[moitie:]))
            pile.append((i, S[:moitie]))
    return total

def process(lignes, processus=None, suivi=False):
    prog = lire(lignes)
    S, i = np.array([CIBLE], dtype=np.int64), 0
    while i < len(prog) and 0 < len(S) <= LIMITE:
        S = etape(S, *prog[i]).copy()
        i += 1
    if i == len(prog) or len(S) == 0:
        return len(S)

    processus = processus or os.cpu_count()
    taches = [(prog, i, m) for m in np.array_split(S, 64 * processus)]
    total, t = 0, time.time()
    with Pool(processus) as pool:
        for fait, n in enumerate(pool.imap_unordered(compter, taches), 1):
            total += n
            if suivi:
                reste = (time.time() - t) / fait * (len(taches) - fait)
                print(f"{fait}/{len(taches)} morceaux, total {total}, "
                      f"reste environ {reste:.0f} s", flush=True)
    return total

if __name__ == "__main__":
    with open("data.txt") as f:
        print(process(f.read().splitlines(), suivi=True))
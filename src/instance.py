import math
from pathlib import Path


def load_instance(name, raw_dir="data/raw"):
    path = Path(raw_dir) / f"{name}.txt"
    if not path.exists():
        path = Path(raw_dir) / name

    # Inizialiizo lista dei nodi e parametri dell'intestazione (N° nodi, N° veicoli, percorso massimo consentito)
    nodes = []
    n = m = None
    tmax = None

    # Suddivido il file .txt in righe
    for line in path.read_text(encoding="utf-8").splitlines():
        parts = line.strip().split()
        if not parts:
            continue

        # Verifico se si tratta di dati di intestazione
        key = parts[0].lower()
        if key == "n":
            n = int(parts[1])
        elif key == "m":
            m = int(parts[1])
        elif key in ("tmax", "t_max", "budget"):
            tmax = float(parts[1])
        # Se no, aggiungo tupla (x, y, score) per ogni nodo
        else:
            nodes.append((float(parts[0]), float(parts[1]), float(parts[2])))

    k = len(nodes)
    #Calcolo la matrice delle distanze per ogni coppia di nodi salvati in precedenza
    dist = [
        [math.hypot(nodes[i][0] - nodes[j][0], nodes[i][1] - nodes[j][1]) for j in range(k)]
        for i in range(k)
    ]

    return {
        "name": name,
        "n": n,
        "m": m,
        "tmax": tmax,
        "scores": [x[2] for x in nodes],
        "dist": dist,
        "start": 0,
        "end": k - 1,
        "candidates": list(range(1, k - 1)),
        "coords": [(x, y) for x, y, _ in nodes],
    }

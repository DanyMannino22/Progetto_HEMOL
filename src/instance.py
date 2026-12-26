from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import numpy as np


@dataclass(frozen=True)
class TOPInstance:

    # Inizializzo istanza TOP
    name: str
    n_declared: int
    m: int
    tmax: float
    coords: np.ndarray       # shape (K, 2), float64
    scores: np.ndarray       # shape (K,), float64
    dist_matrix: np.ndarray  # shape (K, K), float64

    @property
    def num_nodes(self) -> int:
        return int(self.coords.shape[0])

    # Fisso indice deposito partenza s
    @property
    def start_idx(self) -> int:
        return 0

    # Fisso indice deposito arrivo t
    @property
    def end_idx(self) -> int:
        return self.num_nodes - 1

    # Restituisce indice dei punti di interesse
    @property
    def candidates(self) -> list[int]:
        if self.num_nodes <= 2:
            return []
        return list(range(1, self.num_nodes - 1))


# Risolve percorso delle istanze
def _resolve_instance_path(raw_dir: Path, instance_name: str) -> Path:
    candidate_paths = [
        raw_dir / instance_name,
        raw_dir / f"{instance_name}.txt",
    ]
    for path in candidate_paths:
        if path.is_file():
            return path
    raise FileNotFoundError(
        f"Istanza '{instance_name}' non trovata in '{raw_dir}' "
        f"(provato con/senza estensione .txt)."
    )


def load_instance(instance_name: str, raw_dir: str | Path = "data/raw") -> TOPInstance:
    path = _resolve_instance_path(Path(raw_dir), instance_name)

    n_declared: int | None = None
    m: int | None = None
    tmax: float | None = None
    rows: list[tuple[float, float, float]] = []

    with path.open("r", encoding="utf-8") as f:
        for raw_line in f:
            line = raw_line.strip()
            if not line:
                continue

            parts = line.split()
            key = parts[0].lower()

            # Isola i valori di intestazione (numero nodi, num. veicoli e costo massimo)
            if key == "n" and len(parts) >= 2:
                n_declared = int(parts[1])
            elif key == "m" and len(parts) >= 2:
                m = int(parts[1])
            elif key in {"tmax", "t_max", "budget"} and len(parts) >= 2:
                tmax = float(parts[1])
            elif len(parts) >= 3:
                x = float(parts[0])
                y = float(parts[1])
                score = float(parts[2])
                rows.append((x, y, score))
            else:
                raise ValueError(f"Riga non riconosciuta in {path}: '{line}'")

    if n_declared is None or m is None or tmax is None:
        raise ValueError(f"Header incompleto in {path}: n={n_declared}, m={m}, tmax={tmax}")

    if len(rows) != n_declared:
        raise ValueError(
            f"Numero di nodi in {path} ({len(rows)}) diverso da 'n' dichiarato ({n_declared})."
        )

    arr = np.asarray(rows, dtype=np.float64)
    coords = arr[:, :2]
    scores = arr[:, 2]

    # Calcolo contemporaneamente tutte le differenze (x_i - x_j, y_i - y_j) in forma (K, K, 2)
    diff = coords[:, None, :] - coords[None, :, :]

    # Calcolo la distanza euclidea per ogni coppia (i, j)
    dist_matrix = np.hypot(diff[:, :, 0], diff[:, :, 1])

    # Normalizzo nome per combaciare con le chiavi del file bks.json
    clean_name = path.stem if path.suffix == ".txt" else path.name
    return TOPInstance(
        name=clean_name,
        n_declared=n_declared,
        m=m,
        tmax=tmax,
        coords=coords,
        scores=scores,
        dist_matrix=dist_matrix,
    )

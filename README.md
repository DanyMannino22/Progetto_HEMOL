# Team Orienteering Problem (TOP) — Iterated Local Search (ILS)

Progetto per il corso **Heuristics and Metaheuristics for Optimization and Learning** (Prof. Mario Pavone).

## Obiettivo

Risolvere il **Team Orienteering Problem (TOP)** classico tramite **Iterated Local Search (ILS)**, massimizzando la ricompensa raccolta con $m$ veicoli e budget massimo $L$ per percorso.

## Protocollo sperimentale

* **Istanze:** 12 (Set 4–7: `p4.2.j`, `p4.3.j`, `p4.4.j`, `p5.2.j`, `p5.3.k`, `p5.4.m`, `p6.2.d`, `p6.3.g`, `p6.4.j`, `p7.2.d`, `p7.3.h`, `p7.4.g`).
* **Run:** 20 esecuzioni indipendenti per istanza.
* **Stop:** 350.000 valutazioni della funzione obiettivo (FE) per run.

## Struttura

* `data/raw/` — 12 istanze originali (sola lettura)
* `data/bks.json` — valori BKS di riferimento
* `src/` — modello TOP, evaluator FE e algoritmo ILS
* `scripts/` — esecuzione esperimenti e grafici
* `report/` — relazione in LaTeX
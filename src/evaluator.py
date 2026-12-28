# Calcolo lunghezza totale di una rotta
def route_length(inst, route):

    # Inserisco rotta tra nodo iniziale e finale
    seq = [inst["start"], *route, inst["end"]]
    dist = inst["dist"]

    # Somma della distanza di ogni arco consecutivo
    return sum(dist[seq[i]][seq[i + 1]] for i in range(len(seq) - 1))


# Verifico ammissibilità della rotta ed eventuale punteggio
def evaluate_solution(inst, routes):
    if len(routes) > inst["m"]:
        return False, 0.0, ["troppe rotte"]

    # Variabili per tenere traccia di nodi già visitati, nodi ammessi, ecc
    seen = set()
    valid = set(inst["candidates"])
    errors = []

    # Scorro le varie rotte con i prorpi indici
    for i, r in enumerate(routes):
        # Controllo ogni nodo della rotta corrente
        for node in r:
            if node not in valid or node in seen:
                errors.append(f"nodo non valido o duplicato in rotta {i}: {node}")
            seen.add(node)
        # Check su vincolo di budget
        if route_length(inst, r) > inst["tmax"] + 1e-9:
            errors.append(f"budget superato in rotta {i}")

    # sommo ricompense dei nodi unici visitati
    score = sum(inst["scores"][node] for node in seen)
    return len(errors) == 0, score, errors


# Contatore di valutazioni della Funzione obiettivo (FE)
def make_budget(inst, max_fe=350_000):
    state = {"fe": 0, "max_fe": max_fe, "best": 0.0, "best_routes": [], "history": []}

    def eval_fe(routes):
        if state["fe"] >= state["max_fe"]:
            raise RuntimeError("Budget FE esaurito")
        state["fe"] += 1

        # Richiamo verificatore della rotta
        ok, score, errors = evaluate_solution(inst, routes)

        # Aggiorno il best solo se soluzione è ammissibile e migliore
        if ok and score > state["best"]:
            state["best"] = score

            # Salvo una copia delle rotte migliori per evitare mutazioni accidentali
            state["best_routes"] = [list(r) for r in routes]

        # Reigstro il punto per la curva di convergenza
        state["history"].append((state["fe"], state["best"]))
        return ok, score, errors

    return state, eval_fe

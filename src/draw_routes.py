import matplotlib.pyplot as plt


def plot_top_solution(inst, routes, show_distances=True, save_path=None):
    coords = inst["coords"]          # lista di (x, y) per ogni nodo
    scores = inst["scores"]
    dist = inst["dist"]
    start = inst["start"]
    end = inst["end"]

    fig, ax = plt.subplots(figsize=(8, 6))

    # 1. Nodi candidati (dimensione proporzionale allo score)
    xs = [c[0] for c in coords]
    ys = [c[1] for c in coords]
    sizes = [30 + 8 * s for s in scores]
    ax.scatter(xs, ys, s=sizes, c="#cbd5e1", edgecolors="#334155", zorder=2, label="Nodi")

    # 2. Depositi (partenza e arrivo)
    ax.scatter([coords[start][0]], [coords[start][1]], s=140, marker="s", c="#16a34a", zorder=4, label="Start (s)")
    ax.scatter([coords[end][0]], [coords[end][1]], s=140, marker="^", c="#dc2626", zorder=4, label="End (t)")

    # Etichette indice e punteggio
    for idx, (x, y) in enumerate(coords):
        ax.annotate(f"{idx} ({scores[idx]:g})", (x, y), textcoords="offset points", xytext=(5, 5), fontsize=8)

    # 3. Rotte e distanze sugli archi
    colors = plt.rcParams["axes.prop_cycle"].by_key()["color"]
    for r_idx, route in enumerate(routes):
        seq = [start, *route, end]
        color = colors[r_idx % len(colors)]
        route_len = 0.0

        for i in range(len(seq) - 1):
            u, v = seq[i], seq[i + 1]
            x1, y1 = coords[u]
            x2, y2 = coords[v]
            d = dist[u][v]
            route_len += d

            ax.plot([x1, x2], [y1, y2], color=color, linewidth=2, zorder=3,
                    label=f"Rotta {r_idx}" if i == 0 else None)

            if show_distances:
                mx, my = (x1 + x2) / 2, (y1 + y2) / 2
                ax.text(mx, my, f"{d:.1f}", fontsize=7, color=color,
                        ha="center", va="center",
                        bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="none", alpha=0.75))

    ax.set_title(f"{inst['name']} — tmax={inst['tmax']} (show_distances={show_distances})")
    ax.set_xlabel("x")
    ax.set_ylabel("y")
    ax.set_aspect("equal", adjustable="datalim")
    ax.grid(True, linestyle="--", alpha=0.4)
    ax.legend(loc="best", fontsize=8)
    plt.tight_layout()

    if save_path:
        plt.savefig(save_path, dpi=150)
    plt.show()

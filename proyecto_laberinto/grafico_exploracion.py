import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap

from laberinto import ALGORITMOS, leer_laberinto, generar_laberinto


def matriz(grid, explorados, ruta, inicio, fin):
    m = [[0 if ch == "#" else 1 for ch in fila] for fila in grid]
    for (f, c) in explorados:
        m[f][c] = 2
    for (f, c) in ruta:
        m[f][c] = 3
    m[inicio[0]][inicio[1]] = 4
    m[fin[0]][fin[1]] = 4
    return m


def dibujar(grid, ini, fin, archivo, titulo):
    cmap = ListedColormap(["#2b2f36", "#ffffff", "#9ecae9", "#f28e2b", "#2ca02c"])
    fig, ejes = plt.subplots(1, 3, figsize=(12, 4.4))
    for ax, (nombre, alg) in zip(ejes, ALGORITMOS.items()):
        traza = []
        ruta, n = alg(grid, ini, fin, traza)
        ax.imshow(matriz(grid, traza, ruta, ini, fin), cmap=cmap, vmin=0, vmax=4)
        ax.set_title(f"{nombre}: {len(ruta) - 1} pasos, {n} exploradas", fontsize=11)
        ax.axis("off")
    fig.suptitle(titulo, fontsize=12)
    fig.text(0.5, 0.02, "azul = explorada   naranja = ruta final   verde = inicio/fin   gris = pared",
             ha="center", fontsize=9)
    fig.tight_layout(rect=(0, 0.05, 1, 0.95))
    fig.savefig(archivo, dpi=150)


if __name__ == "__main__":
    with open("laberintos/normal.txt", encoding="utf-8") as fh:
        g, i, f = leer_laberinto(fh.read())
    dibujar(g, i, f, "exploracion.png", "Laberinto de ejemplo (11x15): celdas exploradas por algoritmo")
    g, i, f = generar_laberinto(41, 41, semilla=7)
    dibujar(g, i, f, "exploracion_41.png", "Laberinto aleatorio 41x41 (con ciclos): celdas exploradas por algoritmo")
    print("Listo: exploracion.png y exploracion_41.png")

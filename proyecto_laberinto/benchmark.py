import statistics
import time

from laberinto import ALGORITMOS, generar_laberinto

TAMANOS = [21, 101, 301, 501]
REPETICIONES = 5


def medir(alg, g, i, f):
    tiempos = []
    for _ in range(REPETICIONES):
        t0 = time.perf_counter()
        ruta, explorados = alg(g, i, f)
        tiempos.append((time.perf_counter() - t0) * 1000)
    return statistics.median(tiempos), len(ruta) - 1, explorados


if __name__ == "__main__":
    print(f"{'Tamaño':>9} {'Algoritmo':>9} {'Tiempo (ms)':>12} {'Pasos':>8} {'Explorados':>11}")
    print("-" * 54)
    for n in TAMANOS:
        g, i, f = generar_laberinto(n, n, semilla=7)
        for nombre, alg in ALGORITMOS.items():
            ms, pasos, expl = medir(alg, g, i, f)
            print(f"{str(len(g)) + 'x' + str(len(g[0])):>9} {nombre:>9} {ms:>12.2f} {pasos:>8} {expl:>11}")
        print()

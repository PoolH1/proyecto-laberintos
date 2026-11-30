import heapq
import random
import sys
from collections import deque

DIRECCIONES = [(-1, 0), (1, 0), (0, -1), (0, 1)]

def leer_laberinto(texto):
    lineas = [l.rstrip("\n") for l in texto.strip("\n").split("\n") if l.strip() != ""]
    if not lineas:
        raise ValueError("El laberinto está vacío.")
    ancho = len(lineas[0])
    grid, inicio, fin = [], None, None
    for f, linea in enumerate(lineas):
        if len(linea) != ancho:
            raise ValueError(f"La fila {f + 1} tiene longitud distinta a la primera.")
        fila = []
        for c, ch in enumerate(linea):
            if ch not in "#.SE":
                raise ValueError(f"Carácter inválido '{ch}' en fila {f + 1}, columna {c + 1}.")
            if ch == "S":
                if inicio is not None:
                    raise ValueError("Hay más de un inicio 'S'.")
                inicio = (f, c)
                ch = "."
            elif ch == "E":
                if fin is not None:
                    raise ValueError("Hay más de un destino 'E'.")
                fin = (f, c)
                ch = "."
            fila.append(ch)
        grid.append(fila)
    if inicio is None or fin is None:
        raise ValueError("El laberinto debe tener un inicio 'S' y un destino 'E'.")
    return grid, inicio, fin


def vecinos(grid, nodo):
    f, c = nodo
    for df, dc in DIRECCIONES:
        nf, nc = f + df, c + dc
        if 0 <= nf < len(grid) and 0 <= nc < len(grid[0]) and grid[nf][nc] != "#":
            yield (nf, nc)


def reconstruir(padres, inicio, fin):
    ruta, nodo = [], fin
    while nodo is not None:
        ruta.append(nodo)
        nodo = padres[nodo]
    ruta.reverse()
    return ruta

def bfs(grid, inicio, fin, traza=None):
    padres = {inicio: None}
    cola = deque([inicio])
    explorados = 0
    while cola:
        actual = cola.popleft()
        explorados += 1
        if traza is not None:
            traza.append(actual)
        if actual == fin:
            return reconstruir(padres, inicio, fin), explorados
        for v in vecinos(grid, actual):
            if v not in padres:
                padres[v] = actual
                cola.append(v)
    return None, explorados


def dfs(grid, inicio, fin, traza=None):
    
    padres = {inicio: None}
    pila = [inicio]
    explorados = 0
    while pila:
        actual = pila.pop()
        explorados += 1
        if traza is not None:
            traza.append(actual)
        if actual == fin:
            return reconstruir(padres, inicio, fin), explorados
        for v in vecinos(grid, actual):
            if v not in padres:
                padres[v] = actual
                pila.append(v)
    return None, explorados


def manhattan(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def astar(grid, inicio, fin, traza=None):
    padres = {inicio: None}
    g = {inicio: 0}
    heap = [(manhattan(inicio, fin), 0, inicio)]
    cerrados = set()
    explorados = 0
    while heap:
        _, gact, actual = heapq.heappop(heap)
        if actual in cerrados:
            continue
        cerrados.add(actual)
        explorados += 1
        if traza is not None:
            traza.append(actual)
        if actual == fin:
            return reconstruir(padres, inicio, fin), explorados
        for v in vecinos(grid, actual):
            ng = gact + 1
            if ng < g.get(v, float("inf")):
                g[v] = ng
                padres[v] = actual
                heapq.heappush(heap, (ng + manhattan(v, fin), ng, v))
    return None, explorados


ALGORITMOS = {"BFS": bfs, "DFS": dfs, "A*": astar}

def generar_laberinto(filas, columnas, semilla=0, ciclos=0.10):
    rnd = random.Random(semilla)
    filas += 1 - filas % 2
    columnas += 1 - columnas % 2
    g = [["#"] * columnas for _ in range(filas)]
    g[1][1] = "."
    pila = [(1, 1)]
    while pila:
        f, c = pila[-1]
        opciones = []
        for df, dc in DIRECCIONES:
            nf, nc = f + 2 * df, c + 2 * dc
            if 0 < nf < filas - 1 and 0 < nc < columnas - 1 and g[nf][nc] == "#":
                opciones.append((nf, nc, f + df, c + dc))
        if opciones:
            nf, nc, pf, pc = rnd.choice(opciones)
            g[pf][pc] = "."
            g[nf][nc] = "."
            pila.append((nf, nc))
        else:
            pila.pop()
    
    candidatas = [(f, c) for f in range(1, filas - 1) for c in range(1, columnas - 1)
                  if g[f][c] == "#" and ((g[f - 1][c] == "." and g[f + 1][c] == ".") or
                                         (g[f][c - 1] == "." and g[f][c + 1] == "."))]
    rnd.shuffle(candidatas)
    for f, c in candidatas[: int(len(candidatas) * ciclos)]:
        g[f][c] = "."
    return g, (1, 1), (filas - 2, columnas - 2)

def dibujar(grid, inicio, fin, ruta=None):
    marcas = set(ruta) if ruta else set()
    salida = []
    for f, fila in enumerate(grid):
        linea = ""
        for c, ch in enumerate(fila):
            if (f, c) == inicio:
                linea += "S"
            elif (f, c) == fin:
                linea += "E"
            elif (f, c) in marcas:
                linea += "*"
            else:
                linea += ch
        salida.append(linea)
    return "\n".join(salida)


def resolver_y_mostrar(grid, inicio, fin, nombre):
    ruta, explorados = ALGORITMOS[nombre](grid, inicio, fin)
    print(f"\n=== Algoritmo: {nombre} ===")
    if ruta is None:
        print(dibujar(grid, inicio, fin))
        print(f"Resultado: SIN SOLUCIÓN | {explorados} exploradas")
    else:
        print(dibujar(grid, inicio, fin, ruta))
        print(f"Resultado: {len(ruta) - 1} pasos | {explorados} exploradas")
    return ruta, explorados


EJEMPLOS = {
    "1": ("Laberinto normal", "laberintos/normal.txt"),
    "2": ("Laberinto sin solución", "laberintos/sin_solucion.txt"),
    "3": ("Caso límite (inicio junto al destino)", "laberintos/limite.txt"),
}


def menu():
    while True:
        print("\n===== RESOLVEDOR DE LABERINTOS =====")
        for k, (nombre, _) in EJEMPLOS.items():
            print(f" {k}. {nombre}")
        print(" 4. Cargar archivo propio (.txt)")
        print(" 5. Generar laberinto aleatorio")
        print(" 0. Salir")
        op = input("Opción: ").strip()
        if op == "0":
            return
        try:
            if op in EJEMPLOS:
                with open(EJEMPLOS[op][1], encoding="utf-8") as fh:
                    grid, ini, fin = leer_laberinto(fh.read())
            elif op == "4":
                ruta_archivo = input("Ruta del archivo: ").strip()
                with open(ruta_archivo, encoding="utf-8") as fh:
                    grid, ini, fin = leer_laberinto(fh.read())
            elif op == "5":
                n = int(input("Tamaño (ej. 21): "))
                grid, ini, fin = generar_laberinto(n, n, semilla=random.randint(0, 9999))
            else:
                print("Opción no válida.")
                continue
        except (OSError, ValueError) as e:
            print(f"Error: {e}")
            continue
        print("\nLaberinto cargado:")
        print(dibujar(grid, ini, fin))
        alg = input("Algoritmo (BFS / DFS / A* / TODOS): ").strip().upper()
        if alg == "TODOS":
            for nombre in ALGORITMOS:
                resolver_y_mostrar(grid, ini, fin, nombre)
        elif alg in ALGORITMOS:
            resolver_y_mostrar(grid, ini, fin, alg)
        else:
            print("Algoritmo no válido.")


if __name__ == "__main__":
    if len(sys.argv) >= 3:
        with open(sys.argv[1], encoding="utf-8") as fh:
            g, i, f = leer_laberinto(fh.read())
        print(dibujar(g, i, f))
        resolver_y_mostrar(g, i, f, sys.argv[2].upper())
    else:
        menu()

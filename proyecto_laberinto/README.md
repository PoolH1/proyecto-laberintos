# Resolvedor de laberintos (BFS, DFS, A*) - COMP1303A

Requisitos: Python 3.8+ (probado en 3.12). Opcional: `pip install matplotlib` solo para `grafico_exploracion.py`.

    python laberinto.py                              # menú interactivo
    python laberinto.py laberintos/normal.txt BFS    # ejecución directa (BFS, DFS o A*)
    python pruebas.py                                # 6 pruebas automáticas
    python benchmark.py                              # tiempos y celdas exploradas
    python grafico_exploracion.py                    # genera exploracion.png (opcional)

Formato de laberinto (.txt): `#` pared, `.` libre, `S` inicio, `E` destino.
La carpeta capturas_referencia contiene renders de la salida real; reemplácelas por capturas propias.

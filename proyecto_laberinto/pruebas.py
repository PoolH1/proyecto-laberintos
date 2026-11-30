import unittest

from laberinto import ALGORITMOS, generar_laberinto, leer_laberinto, vecinos


def cargar(nombre):
    with open(f"laberintos/{nombre}.txt", encoding="utf-8") as fh:
        return leer_laberinto(fh.read())


def ruta_valida(grid, ruta, inicio, fin):
    if ruta[0] != inicio or ruta[-1] != fin:
        return False
    for a, b in zip(ruta, ruta[1:]):
        if b not in set(vecinos(grid, a)):
            return False
    return True


class PruebasLaberinto(unittest.TestCase):
    def test_normal_ruta_optima(self):
        g, i, f = cargar("normal")
        pasos = {}
        for nombre, alg in ALGORITMOS.items():
            ruta, _ = alg(g, i, f)
            self.assertIsNotNone(ruta, nombre)
            self.assertTrue(ruta_valida(g, ruta, i, f), nombre)
            pasos[nombre] = len(ruta) - 1
        self.assertEqual(pasos["BFS"], 15)
        self.assertEqual(pasos["A*"], 15)     
        self.assertGreaterEqual(pasos["DFS"], 15)  

    def test_limite_inicio_junto_al_destino(self):
        g, i, f = cargar("limite")
        for nombre, alg in ALGORITMOS.items():
            ruta, _ = alg(g, i, f)
            self.assertEqual(len(ruta) - 1, 1, nombre)

    def test_sin_solucion(self):
        g, i, f = cargar("sin_solucion")
        for nombre, alg in ALGORITMOS.items():
            ruta, _ = alg(g, i, f)
            self.assertIsNone(ruta, nombre)

    def test_inicio_igual_destino(self):
        g, i, _ = cargar("normal")
        for nombre, alg in ALGORITMOS.items():
            ruta, _ = alg(g, i, i)
            self.assertEqual(ruta, [i], nombre)

    def test_entradas_invalidas(self):
        for texto in ["", "#####\n#S..#\n#####", "#####\n#SE.#\n####", "#####\n#SEX#\n#####", "#S#E#S#"]:
            with self.assertRaises(ValueError, msg=repr(texto)):
                leer_laberinto(texto)

    def test_aleatorios_bfs_y_astar_coinciden(self):
        for semilla in range(30):
            g, i, f = generar_laberinto(25, 25, semilla=semilla)
            rb, _ = ALGORITMOS["BFS"](g, i, f)
            ra, _ = ALGORITMOS["A*"](g, i, f)
            rd, _ = ALGORITMOS["DFS"](g, i, f)
            self.assertEqual(len(rb), len(ra), f"semilla {semilla}")
            self.assertTrue(ruta_valida(g, rd, i, f), f"semilla {semilla}")
            self.assertGreaterEqual(len(rd), len(rb))


if __name__ == "__main__":
    unittest.main(verbosity=2)

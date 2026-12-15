"""Potencias enteras. Cada entrada de la traza registra un producto ejecutado."""
import sys


def medir(base, exponente):
    """Devuelve valor y trazas lineal y rápida para una base entera y exponente natural.

    Cada par indica el exponente de entrada y el de la llamada siguiente.
    Se amplía temporalmente la pila para la recursión lineal del vídeo.
    """
    if not isinstance(exponente, int) or exponente < 0:
        raise ValueError("Se requiere un exponente natural")
    pasos, saltos = [], []

    def lineal(b, e):
        """Devuelve b elevado a e natural y cuenta cada producto al regresar."""
        if e == 0:
            return 1
        valor = b * lineal(b, e - 1)
        pasos.append((e, e - 1))
        return valor

    def rapida(b, e):
        """Devuelve b elevado a e natural. Se cuenta incluso el último cuadrado."""
        if e == 0:
            return 1
        cuadrado = b * b
        saltos.append((e, e // 2))
        parcial = rapida(cuadrado, e // 2)
        if e % 2:
            parcial *= b
            saltos.append((e, e // 2))
        return parcial

    limite = sys.getrecursionlimit()
    try:
        sys.setrecursionlimit(max(limite, exponente + 300))
        valor = lineal(base, exponente)
        otro = rapida(base, exponente)
        if valor != otro or valor != pow(base, exponente):
            raise ArithmeticError("Las potencias difieren")
        return valor, pasos, saltos
    finally:
        sys.setrecursionlimit(limite)


if __name__ == "__main__":
    for b, e in [(2, 10), (2, 100), (2, 1000), (3, 15)]:
        v, l, r = medir(b, e)
        print(b, e, v, len(l), len(r))

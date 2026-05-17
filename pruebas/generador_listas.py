"""
Generador de listas para las pruebas de algoritmos.

Provee funciones para crear listas ordenadas, desordenadas e invertidas
de cualquier tamano, usadas como entrada en los algoritmos de busqueda
y ordenamiento.
"""

import random


def lista_ordenada(tamano):
    """
    Genera una lista ordenada ascendentemente.

    Entradas:
        tamano (int): Cantidad de elementos de la lista.

    Salida:
        list: Lista con valores de 0 a tamano-1 en orden ascendente.

    Restricciones:
        - tamano debe ser un entero no negativo.

    Funcionamiento:
        Usa range para generar una secuencia consecutiva de enteros
        desde 0 hasta tamano-1 y la convierte a lista.
    """
    return list(range(tamano))


def lista_invertida(tamano):
    """
    Genera una lista ordenada descendentemente.

    Entradas:
        tamano (int): Cantidad de elementos de la lista.

    Salida:
        list: Lista con valores de tamano-1 a 0 en orden descendente.

    Restricciones:
        - tamano debe ser un entero no negativo.

    Funcionamiento:
        Usa range con paso negativo para generar la secuencia inversa.
    """
    return list(range(tamano - 1, -1, -1))


def lista_desordenada(tamano, semilla=42):
    """
    Genera una lista de numeros aleatorios.

    Entradas:
        tamano (int): Cantidad de elementos de la lista.
        semilla (int): Semilla para el generador aleatorio (para
            obtener resultados reproducibles).

    Salida:
        list: Lista de enteros aleatorios en el rango [0, tamano*10].

    Restricciones:
        - tamano debe ser un entero no negativo.

    Funcionamiento:
        Configura la semilla del generador para que los resultados
        sean reproducibles entre ejecuciones. Genera tamano numeros
        aleatorios usando random.randint.
    """
    random.seed(semilla)
    return [random.randint(0, tamano * 10) for _ in range(tamano)]

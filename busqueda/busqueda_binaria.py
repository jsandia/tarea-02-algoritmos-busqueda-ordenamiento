"""
Algoritmo de Busqueda Binaria.

Implementaciones iterativa y recursiva del algoritmo de busqueda
binaria sobre listas ordenadas.
"""


def busqueda_binaria_iterativa(lista, objetivo):
    """
    Busca un elemento en una lista ordenada dividiendo el rango por la mitad.

    Entradas:
        lista (list): Lista ORDENADA ascendentemente donde se busca.
        objetivo: Valor que se desea encontrar.

    Salida:
        int: Indice del elemento si se encuentra, -1 si no esta.

    Restricciones:
        - La lista DEBE estar ordenada en forma ascendente.
        - Los elementos deben ser comparables.

    Funcionamiento:
        Define dos indices: bajo (inicio) y alto (final).
        Calcula el indice central. Compara el elemento central con
        el objetivo:
          - Si son iguales, retorna el indice central.
          - Si el objetivo es menor, busca en la mitad izquierda.
          - Si el objetivo es mayor, busca en la mitad derecha.
        Repite hasta encontrar el elemento o que bajo supere a alto.

    Complejidad: O(log n) en el peor caso.
    """
    bajo = 0
    alto = len(lista) - 1
    while bajo <= alto:
        central = (bajo + alto) // 2
        if lista[central] == objetivo:
            return central
        elif objetivo < lista[central]:
            alto = central - 1
        else:
            bajo = central + 1
    return -1


def busqueda_binaria_recursiva(lista, objetivo, bajo=0, alto=None):
    """
    Busca un elemento en una lista ordenada usando recursion.

    Entradas:
        lista (list): Lista ORDENADA ascendentemente donde se busca.
        objetivo: Valor que se desea encontrar.
        bajo (int): Indice inferior del rango de busqueda.
        alto (int): Indice superior del rango de busqueda.

    Salida:
        int: Indice del elemento si se encuentra, -1 si no esta.

    Restricciones:
        - La lista DEBE estar ordenada en forma ascendente.
        - Los elementos deben ser comparables.

    Funcionamiento:
        Caso base: si bajo > alto, el elemento no esta, retorna -1.
        Calcula el indice central. Si el elemento central es el
        objetivo, retorna su indice. Si no, llama recursivamente
        en la mitad correspondiente.

    Complejidad: O(log n) en el peor caso.
    """
    if alto is None:
        alto = len(lista) - 1
    if bajo > alto:
        return -1
    central = (bajo + alto) // 2
    if lista[central] == objetivo:
        return central
    elif objetivo < lista[central]:
        return busqueda_binaria_recursiva(lista, objetivo, bajo, central - 1)
    else:
        return busqueda_binaria_recursiva(lista, objetivo, central + 1, alto)

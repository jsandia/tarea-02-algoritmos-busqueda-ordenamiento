"""
Algoritmo de Ordenamiento por Seleccion.

Implementaciones iterativa y recursiva del algoritmo de ordenamiento
por seleccion.
"""


def seleccion_iterativa(lista):
    """
    Ordena una lista en orden ascendente usando seleccion.

    Entradas:
        lista (list): Lista de elementos a ordenar.

    Salida:
        list: La misma lista ordenada de menor a mayor.

    Restricciones:
        - Los elementos deben ser comparables entre si.
        - Modifica la lista original.

    Funcionamiento:
        Para cada posicion i de la lista, busca el elemento mas
        pequeno desde i hasta el final. Intercambia ese elemento
        con la posicion i. Al terminar, la lista queda ordenada.

    Complejidad: O(n^2) en todos los casos.
    """
    n = len(lista)
    for i in range(n - 1):
        indice_menor = i
        for j in range(i + 1, n):
            if lista[j] < lista[indice_menor]:
                indice_menor = j
        if i != indice_menor:
            lista[i], lista[indice_menor] = lista[indice_menor], lista[i]
    return lista


def seleccion_recursiva(lista, inicio=0):
    """
    Ordena una lista en orden ascendente usando seleccion recursiva.

    Entradas:
        lista (list): Lista de elementos a ordenar.
        inicio (int): Posicion desde donde se ordena.

    Salida:
        list: La misma lista ordenada de menor a mayor.

    Restricciones:
        - Los elementos deben ser comparables entre si.
        - Para listas grandes requiere aumentar el limite de recursion
          con sys.setrecursionlimit().
        - Modifica la lista original.

    Funcionamiento:
        Caso base: si inicio llega al final, la lista esta ordenada.
        Busca el elemento menor desde inicio hasta el final.
        Lo intercambia con la posicion inicio. Llama recursivamente
        con inicio + 1.

    Complejidad: O(n^2) en todos los casos.
    """
    n = len(lista)
    if inicio >= n - 1:
        return lista
    indice_menor = inicio
    for j in range(inicio + 1, n):
        if lista[j] < lista[indice_menor]:
            indice_menor = j
    if inicio != indice_menor:
        lista[inicio], lista[indice_menor] = lista[indice_menor], lista[inicio]
    return seleccion_recursiva(lista, inicio + 1)

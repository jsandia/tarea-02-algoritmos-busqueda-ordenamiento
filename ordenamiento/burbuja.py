"""
Algoritmo de Ordenamiento Burbuja.

Implementaciones iterativa y recursiva del algoritmo de ordenamiento
por burbuja.
"""


def burbuja_iterativa(lista):
    """
    Ordena una lista en orden ascendente usando el metodo burbuja.

    Entradas:
        lista (list): Lista de elementos a ordenar.

    Salida:
        list: La misma lista ordenada de menor a mayor.

    Restricciones:
        - Los elementos deben ser comparables entre si.
        - Modifica la lista original.

    Funcionamiento:
        Realiza varias pasadas sobre la lista. En cada pasada
        compara pares de elementos adyacentes. Si estan en orden
        incorrecto, los intercambia. Despues de cada pasada, el
        elemento mayor queda al final. Si en una pasada no hubo
        intercambios, la lista ya esta ordenada y termina.

    Complejidad: O(n^2) en el peor caso, O(n) si ya esta ordenada.
    """
    n = len(lista)
    for pasada in range(n - 1):
        intercambio = False
        for j in range(n - pasada - 1):
            if lista[j] > lista[j + 1]:
                lista[j], lista[j + 1] = lista[j + 1], lista[j]
                intercambio = True
        if not intercambio:
            break
    return lista


def burbuja_recursiva(lista, n=None):
    """
    Ordena una lista en orden ascendente usando burbuja recursivo.

    Entradas:
        lista (list): Lista de elementos a ordenar.
        n (int): Tamano del sub-rango a procesar (None = toda la lista).

    Salida:
        list: La misma lista ordenada de menor a mayor.

    Restricciones:
        - Los elementos deben ser comparables entre si.
        - Para listas grandes requiere aumentar el limite de recursion
          con sys.setrecursionlimit().
        - Modifica la lista original.

    Funcionamiento:
        Caso base: si n <= 1, la lista ya esta ordenada.
        Hace una pasada completa intercambiando elementos
        adyacentes desordenados. Si no hubo intercambios, la lista
        ya esta ordenada y termina. Si los hubo, se llama a si
        misma con n-1, ya que el elemento mayor ya esta en su
        posicion final.

    Complejidad: O(n^2) en el peor caso, O(n) si ya esta ordenada.
    """
    if n is None:
        n = len(lista)
    if n <= 1:
        return lista
    intercambio = False
    for j in range(n - 1):
        if lista[j] > lista[j + 1]:
            lista[j], lista[j + 1] = lista[j + 1], lista[j]
            intercambio = True
    if not intercambio:
        return lista
    return burbuja_recursiva(lista, n - 1)

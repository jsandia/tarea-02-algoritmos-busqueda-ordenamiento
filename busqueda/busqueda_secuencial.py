"""
Algoritmo de Busqueda Secuencial (Lineal).

Implementaciones iterativa y recursiva del algoritmo de busqueda
secuencial sobre listas.
"""


def busqueda_secuencial_iterativa(lista, objetivo):
    """
    Busca un elemento en una lista recorriendola desde el inicio.

    Entradas:
        lista (list): Lista de elementos donde se realiza la busqueda.
        objetivo: Valor que se desea encontrar.

    Salida:
        int: Indice del elemento si se encuentra, -1 si no esta.

    Restricciones:
        - La lista puede estar ordenada o desordenada.
        - Los elementos deben ser comparables con el objetivo.

    Funcionamiento:
        Recorre cada posicion de la lista de izquierda a derecha.
        Compara cada elemento con el objetivo. Si lo encuentra,
        retorna el indice. Si recorre toda la lista sin encontrarlo,
        retorna -1.

    Complejidad: O(n) en el peor caso.
    """
    for i in range(len(lista)):
        if lista[i] == objetivo:
            return i
    return -1


def busqueda_secuencial_recursiva(lista, objetivo, indice=0):
    """
    Busca un elemento en una lista usando recursion.

    Entradas:
        lista (list): Lista de elementos donde se realiza la busqueda.
        objetivo: Valor que se desea encontrar.
        indice (int): Posicion actual a evaluar (inicia en 0).

    Salida:
        int: Indice del elemento si se encuentra, -1 si no esta.

    Restricciones:
        - La lista puede estar ordenada o desordenada.
        - Para listas grandes puede requerir aumentar el limite de
          recursion con sys.setrecursionlimit().

    Funcionamiento:
        Caso base 1: si el indice llega al tamano de la lista, no se
        encontro el elemento, retorna -1.
        Caso base 2: si el elemento en la posicion actual es el
        objetivo, retorna el indice.
        Caso recursivo: llama a la funcion con el siguiente indice.

    Complejidad: O(n) en el peor caso.
    """
    if indice >= len(lista):
        return -1
    if lista[indice] == objetivo:
        return indice
    return busqueda_secuencial_recursiva(lista, objetivo, indice + 1)

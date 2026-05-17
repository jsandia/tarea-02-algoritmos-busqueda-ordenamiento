"""
Algoritmo de Ordenamiento Rapido (Quicksort).

Implementaciones iterativa y recursiva del algoritmo quicksort
usando el elemento central como pivote.
"""


def quicksort_recursivo(lista, primero=0, ultimo=None):
    """
    Ordena una lista en orden ascendente usando quicksort recursivo.

    Entradas:
        lista (list): Lista de elementos a ordenar.
        primero (int): Indice inicial del sub-rango.
        ultimo (int): Indice final del sub-rango (None = ultima posicion).

    Salida:
        list: La misma lista ordenada de menor a mayor.

    Restricciones:
        - Los elementos deben ser comparables entre si.
        - Usa el elemento central como pivote para evitar el peor
          caso en listas ya ordenadas.
        - Modifica la lista original.

    Funcionamiento:
        Selecciona el elemento central como pivote. Reorganiza la
        lista para que los elementos menores al pivote queden a la
        izquierda y los mayores a la derecha. Luego ordena
        recursivamente las dos particiones.

    Complejidad: O(n log n) en promedio, O(n^2) en el peor caso.
    """
    if ultimo is None:
        ultimo = len(lista) - 1
    i = primero
    j = ultimo
    central = (primero + ultimo) // 2
    pivote = lista[central]
    while i <= j:
        while lista[i] < pivote:
            i += 1
        while lista[j] > pivote:
            j -= 1
        if i <= j:
            lista[i], lista[j] = lista[j], lista[i]
            i += 1
            j -= 1
    if primero < j:
        quicksort_recursivo(lista, primero, j)
    if i < ultimo:
        quicksort_recursivo(lista, i, ultimo)
    return lista


def quicksort_iterativo(lista):
    """
    Ordena una lista en orden ascendente usando quicksort iterativo.

    Entradas:
        lista (list): Lista de elementos a ordenar.

    Salida:
        list: La misma lista ordenada de menor a mayor.

    Restricciones:
        - Los elementos deben ser comparables entre si.
        - Usa una pila explicita para simular la recursion.
        - Usa el elemento central como pivote.
        - Modifica la lista original.

    Funcionamiento:
        Usa una pila (lista) para guardar los rangos pendientes
        de ordenar. En cada iteracion saca un rango, hace la
        particion (igual que la version recursiva) y agrega los
        dos sub-rangos resultantes a la pila.

    Complejidad: O(n log n) en promedio, O(n^2) en el peor caso.
    """
    if len(lista) <= 1:
        return lista
    pila = [(0, len(lista) - 1)]
    while pila:
        primero, ultimo = pila.pop()
        if primero >= ultimo:
            continue
        i = primero
        j = ultimo
        central = (primero + ultimo) // 2
        pivote = lista[central]
        while i <= j:
            while lista[i] < pivote:
                i += 1
            while lista[j] > pivote:
                j -= 1
            if i <= j:
                lista[i], lista[j] = lista[j], lista[i]
                i += 1
                j -= 1
        if primero < j:
            pila.append((primero, j))
        if i < ultimo:
            pila.append((i, ultimo))
    return lista

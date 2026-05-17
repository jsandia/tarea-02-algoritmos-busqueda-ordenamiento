"""
Script principal de medicion de tiempos de los algoritmos.

Ejecuta cada algoritmo (iterativo y recursivo) sobre listas de tamanos
10, 100, 1000 y 10000 en escenarios ordenado, desordenado e invertido.
Cada prueba se promedia sobre 5 corridas para mayor precision.

Salida: resultados/resultados.csv con todas las mediciones.
"""

import os
import sys
import time
import csv

# Permite importar desde las carpetas hermanas (busqueda/, ordenamiento/)
# al agregar la raiz del proyecto al path de Python.
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RAIZ)

from busqueda.busqueda_secuencial import (
    busqueda_secuencial_iterativa,
    busqueda_secuencial_recursiva,
)
from busqueda.busqueda_binaria import (
    busqueda_binaria_iterativa,
    busqueda_binaria_recursiva,
)
from ordenamiento.burbuja import burbuja_iterativa, burbuja_recursiva
from ordenamiento.seleccion import seleccion_iterativa, seleccion_recursiva
from ordenamiento.quicksort import quicksort_iterativo, quicksort_recursivo
from pruebas.generador_listas import (
    lista_ordenada,
    lista_invertida,
    lista_desordenada,
)


# Aumentar limite de recursion para soportar n=10000 en versiones recursivas
sys.setrecursionlimit(20000)

# Configuracion de la prueba
TAMANOS = [10, 100, 1000, 10000]
REPETICIONES = 5
# Elemento a buscar: -1 nunca esta en las listas (peor caso)
OBJETIVO_NO_EXISTENTE = -1


def medir_tiempo(funcion, lista, *args_extra):
    """
    Mide el tiempo promedio de ejecucion de una funcion.

    Entradas:
        funcion: La funcion a medir.
        lista: La lista de entrada (se copia para no modificar la original).
        *args_extra: Argumentos adicionales que recibe la funcion.

    Salida:
        float: Tiempo promedio en segundos.

    Funcionamiento:
        Ejecuta la funcion REPETICIONES veces sobre una copia de la
        lista. Mide el tiempo con time.perf_counter() y retorna el
        promedio.
    """
    tiempos = []
    for _ in range(REPETICIONES):
        copia = list(lista)
        inicio = time.perf_counter()
        funcion(copia, *args_extra)
        fin = time.perf_counter()
        tiempos.append(fin - inicio)
    return sum(tiempos) / len(tiempos)


def ejecutar_busquedas(tamano, lista_ord, lista_des, resultados):
    """Ejecuta las pruebas de busqueda y agrega los resultados."""
    # Busqueda secuencial sobre lista ordenada
    t = medir_tiempo(busqueda_secuencial_iterativa, lista_ord, OBJETIVO_NO_EXISTENTE)
    resultados.append(["Busqueda Secuencial", "Iterativa", "Ordenada", tamano, t])
    print(f"  Sec. Iter. (Ordenada):     {t:.6f}s")

    t = medir_tiempo(busqueda_secuencial_recursiva, lista_ord, OBJETIVO_NO_EXISTENTE)
    resultados.append(["Busqueda Secuencial", "Recursiva", "Ordenada", tamano, t])
    print(f"  Sec. Rec.  (Ordenada):     {t:.6f}s")

    # Busqueda secuencial sobre lista desordenada
    t = medir_tiempo(busqueda_secuencial_iterativa, lista_des, OBJETIVO_NO_EXISTENTE)
    resultados.append(["Busqueda Secuencial", "Iterativa", "Desordenada", tamano, t])
    print(f"  Sec. Iter. (Desordenada):  {t:.6f}s")

    t = medir_tiempo(busqueda_secuencial_recursiva, lista_des, OBJETIVO_NO_EXISTENTE)
    resultados.append(["Busqueda Secuencial", "Recursiva", "Desordenada", tamano, t])
    print(f"  Sec. Rec.  (Desordenada):  {t:.6f}s")

    # Busqueda binaria (solo sobre lista ordenada)
    t = medir_tiempo(busqueda_binaria_iterativa, lista_ord, OBJETIVO_NO_EXISTENTE)
    resultados.append(["Busqueda Binaria", "Iterativa", "Ordenada", tamano, t])
    print(f"  Bin. Iter. (Ordenada):     {t:.6f}s")

    t = medir_tiempo(busqueda_binaria_recursiva, lista_ord, OBJETIVO_NO_EXISTENTE)
    resultados.append(["Busqueda Binaria", "Recursiva", "Ordenada", tamano, t])
    print(f"  Bin. Rec.  (Ordenada):     {t:.6f}s")


def ejecutar_ordenamientos(tamano, lista_ord, lista_des, lista_inv, resultados):
    """Ejecuta las pruebas de ordenamiento y agrega los resultados."""
    algoritmos = [
        ("Burbuja", burbuja_iterativa, burbuja_recursiva),
        ("Seleccion", seleccion_iterativa, seleccion_recursiva),
        ("Quicksort", quicksort_iterativo, quicksort_recursivo),
    ]
    escenarios = [
        ("Ordenada", lista_ord),
        ("Desordenada", lista_des),
        ("Invertida", lista_inv),
    ]
    for nombre_alg, fn_iter, fn_rec in algoritmos:
        for nombre_esc, lista in escenarios:
            t = medir_tiempo(fn_iter, lista)
            resultados.append([nombre_alg, "Iterativa", nombre_esc, tamano, t])
            print(f"  {nombre_alg:9s} Iter. ({nombre_esc:11s}): {t:.6f}s")

            t = medir_tiempo(fn_rec, lista)
            resultados.append([nombre_alg, "Recursiva", nombre_esc, tamano, t])
            print(f"  {nombre_alg:9s} Rec.  ({nombre_esc:11s}): {t:.6f}s")


def main():
    """Ejecuta todas las pruebas y guarda los resultados."""
    resultados = []

    for tamano in TAMANOS:
        print(f"\n=== Tamano: {tamano} ===")
        lista_ord = lista_ordenada(tamano)
        lista_des = lista_desordenada(tamano)
        lista_inv = lista_invertida(tamano)

        ejecutar_busquedas(tamano, lista_ord, lista_des, resultados)
        ejecutar_ordenamientos(tamano, lista_ord, lista_des, lista_inv, resultados)

    # El CSV se guarda en resultados/ (se crea la carpeta si no existe)
    carpeta_salida = os.path.join(RAIZ, "resultados")
    os.makedirs(carpeta_salida, exist_ok=True)
    ruta_csv = os.path.join(carpeta_salida, "resultados.csv")
    with open(ruta_csv, "w", newline="", encoding="utf-8") as archivo:
        writer = csv.writer(archivo)
        writer.writerow(["Algoritmo", "Enfoque", "Escenario", "Tamano", "Tiempo (s)"])
        writer.writerows(resultados)

    print(f"\nResultados guardados en {ruta_csv}")
    print(f"Total de pruebas ejecutadas: {len(resultados)}")


if __name__ == "__main__":
    main()

# -*- coding: utf-8 -*-
"""
Universidad Nacional Abierta y a Distancia - UNAD
Curso: Fundamentos de Programación (213022)
Fase 5 - Evaluación Final POA
Problema 1: Nivel de compromiso de sesiones de clientes
Estudiante: Oscar Fabian Romero Moreno

Descripción:
    Una matriz almacena las sesiones de clientes en una plataforma digital
    con el formato [ID del cliente, Duración (segundos), Número de clics].
    El programa clasifica cada sesión como "Alto", "Medio" o "Bajo"
    y muestra un informe con el ID del cliente y su clasificación.
"""

# ---------------------------------------------------------------
# Constantes (umbrales de la lógica de negocio)
# ---------------------------------------------------------------
DURACION_ALTA = 180   # segundos: más de esto puede ser compromiso alto
CLICS_ALTOS = 8       # clics: más de esto puede ser compromiso alto
DURACION_BAJA = 60    # segundos: menos de esto es compromiso bajo
CLICS_BAJOS = 3       # clics: menos de esto es compromiso bajo

# Posiciones (columnas) de cada dato dentro de una fila de la matriz
COL_ID = 0
COL_DURACION = 1
COL_CLICS = 2

# ---------------------------------------------------------------
# Datos iniciales: matriz con al menos 5 sesiones
# Formato de cada fila: [ID del cliente, Duración (s), Número de clics]
# ---------------------------------------------------------------
sesiones = [
    ["C001", 250, 12],   # Alto: 250 > 180 y 12 > 8
    ["C002", 45, 10],    # Bajo: 45 < 60
    ["C003", 120, 5],    # Medio: no cumple Alto ni Bajo
    ["C004", 300, 2],    # Bajo: 2 < 3 clics
    ["C005", 200, 8],    # Medio: 8 clics no es mayor que 8
    ["C006", 181, 9],    # Alto: 181 > 180 y 9 > 8
    ["C007", 60, 3],     # Medio: 60 no es menor que 60 y 3 no es menor que 3
]


# ---------------------------------------------------------------
# Módulo: función que clasifica el compromiso de una sesión
# ---------------------------------------------------------------
def clasificar_compromiso(duracion, clics):
    """
    Recibe la duración de la sesión (en segundos) y el número de clics,
    y retorna la clasificación de compromiso: "Alto", "Bajo" o "Medio".
    """
    if duracion > DURACION_ALTA and clics > CLICS_ALTOS:
        return "Alto"
    elif duracion < DURACION_BAJA or clics < CLICS_BAJOS:
        return "Bajo"
    else:
        return "Medio"


# ---------------------------------------------------------------
# Procedimiento: muestra el informe recorriendo la matriz
# ---------------------------------------------------------------
def mostrar_informe(matriz):
    """
    Recorre la matriz de sesiones, clasifica cada una con la función
    clasificar_compromiso() y muestra el informe en pantalla.
    También cuenta cuántas sesiones hay en cada nivel.
    """
    conteo = {"Alto": 0, "Medio": 0, "Bajo": 0}

    print("=" * 52)
    print("   INFORME DE COMPROMISO DE SESIONES DE CLIENTES")
    print("=" * 52)
    print(f"{'ID Cliente':<12}{'Duración (s)':>14}{'Clics':>8}{'Compromiso':>14}")
    print("-" * 52)

    for fila in matriz:
        id_cliente = fila[COL_ID]
        duracion = fila[COL_DURACION]
        clics = fila[COL_CLICS]

        clasificacion = clasificar_compromiso(duracion, clics)
        conteo[clasificacion] += 1

        print(f"{id_cliente:<12}{duracion:>14}{clics:>8}{clasificacion:>14}")

    print("-" * 52)
    print(f"Total de sesiones evaluadas: {len(matriz)}")
    print(f"Alto: {conteo['Alto']}   Medio: {conteo['Medio']}   Bajo: {conteo['Bajo']}")
    print("=" * 52)


# ---------------------------------------------------------------
# Programa principal
# ---------------------------------------------------------------
def main():
    mostrar_informe(sesiones)


if __name__ == "__main__":
    main()

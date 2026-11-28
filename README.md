# Fase 5 - Evaluación Final POA — Problema 1

**Curso:** Fundamentos de Programación (213022) — UNAD
**Estudiante:** Oscar Fabian Romero Moreno — Grupo 213022_2204

## Descripción
Programa en Python que evalúa el nivel de compromiso de sesiones de clientes en una plataforma digital.
Los datos se guardan en una matriz con el formato `[ID del cliente, Duración (s), Número de clics]`.

## Lógica de clasificación
| Clasificación | Condición |
|---|---|
| Alto  | Duración > 180 s **y** clics > 8 |
| Bajo  | Duración < 60 s **o** clics < 3 |
| Medio | Cualquier otro caso |

## Ejecución
```bash
python compromiso_sesiones.py
```

## Estructura del código
- `sesiones`: matriz con 7 sesiones de ejemplo.
- `clasificar_compromiso(duracion, clics)`: función que retorna "Alto", "Medio" o "Bajo".
- `mostrar_informe(matriz)`: recorre la matriz con un ciclo `for` y muestra el informe.

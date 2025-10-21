
"""Ejercicio 2
"""

import collections

compras = [
    "Luis", "Ana", "Luis", "Carlos", "Marta", "Ana", "Sofía",
    "Elena", "Luis", "Carlos"
]
registrados = [
    "Ana", "Carlos", "Marta", "Elena"
]

conjunto_compras = set(compras)
conjunto_registrados = set(registrados)

clientes_nuevos_no_registrados = conjunto_compras - conjunto_registrados
clientes_ordenados_sin_duplicados_dict = collections.OrderedDict()

for cliente in compras:
    clientes_ordenados_sin_duplicados_dict[cliente] = None

clientes_unicos_ordenados = list(clientes_ordenados_sin_duplicados_dict.keys())

contador_compras = collections.Counter(compras)

resumen_clientes_frecuentes = {
    cliente: f"Ha comprado {cantidad} veces"
    for cliente, cantidad in contador_compras.items()
    if cantidad > 1
}

print("--- Bloque 1: Clientes nuevos no registrados ---")
print(clientes_nuevos_no_registrados)

print("\n--- Bloque 2: Lista de clientes únicos (Orden original conservado) ---")
print(clientes_unicos_ordenados)

print("\n--- Bloque 3: Resumen por cliente frecuente (Más de 1 compra) ---")
print(resumen_clientes_frecuentes)

# Auditoría de Inventario - Ejercicio 3
# Universidad Nacional Abierta y a Distancia - UNAD
# Curso: Fundamentos de Programación

# -------------------------------
# MATRIZ DE INVENTARIO
# -------------------------------
inventario = [
    ["A001", "Teclado", 3, 5],
    ["A002", "Mouse", 10, 8],
    ["A003", "Monitor", 2, 4],
    ["A004", "Impresora", 6, 6],
    ["A005", "USB", 15, 10]
]

# -------------------------------
# FUNCIÓN PARA CALCULAR PEDIDOS
# -------------------------------
def calcular_pedido(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0

# -------------------------------
# GENERAR LISTA DE PEDIDOS
# -------------------------------
print("=== LISTA DE PEDIDOS ===")
for articulo in inventario:
    codigo, nombre, stock_actual, stock_minimo = articulo
    cantidad_pedir = calcular_pedido(stock_actual, stock_minimo)
    print(f"Artículo: {nombre} | Cantidad a pedir: {cantidad_pedir}")

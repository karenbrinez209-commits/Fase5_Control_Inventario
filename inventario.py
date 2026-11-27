# Programa de control de inventario

# Matriz con los datos de los artículos
# [Código, Nombre, Stock actual, Stock mínimo]

inventario = [
    ["A001", "Teclado", 8, 15],
    ["A002", "Mouse", 20, 12],
    ["A003", "Monitor", 4, 10],
    ["A004", "Audífonos", 6, 10],
    ["A005", "Impresora", 9, 9],
    ["A006", "Memoria USB", 3, 15]
]
# Función para calcular las unidades que se deben solicitar

def calcular_reabastecimiento(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        cantidad_solicitar = stock_minimo - stock_actual
    else:
        cantidad_solicitar = 0

    return cantidad_solicitar
# Recorrer el inventario y mostrar los resultados

print("===== CONTROL DE INVENTARIO =====")

for articulo in inventario:
    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad = calcular_reabastecimiento(stock_actual, stock_minimo)

    print("--------------------------------")
    print("Código:", codigo)
    print("Artículo:", nombre)
    print("Unidades a solicitar:", cantidad)
    
    # Calcular el total de unidades a solicitar

total = 0

for articulo in inventario:
    total += calcular_reabastecimiento(articulo[2], articulo[3])

print("--------------------------------")
print("Total de unidades por solicitar:", total)
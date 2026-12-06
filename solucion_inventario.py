# Programa para controlar el reabastecimiento de inventario
# Curso: Fundamentos de Programacion
# Fase 5 - Evaluacion Final POA

def calcular_cantidad_pedir(stock_actual, stock_minimo):
    """
    Calcula cuantas unidades se deben pedir.
    Si el stock actual esta por debajo del minimo, se pide la diferencia.
    En caso contrario, no es necesario pedir unidades.
    """
    if stock_actual < stock_minimo:
        cantidad = stock_minimo - stock_actual
    else:
        cantidad = 0

    return cantidad


# Matriz de inventario:
# [Codigo, Nombre del articulo, Stock actual, Stock minimo requerido]
inventario = [
    [101, "Arroz", 8, 15],
    [102, "Aceite", 20, 10],
    [103, "Azucar", 4, 12],
    [104, "Cafe", 6, 8],
    [105, "Leche", 18, 18]
]


def mostrar_reabastecimiento():
    print("REPORTE DE REABASTECIMIENTO")
    print("---------------------------------------------")
    print("{:<10} {:<15} {:<15}".format("Codigo", "Articulo", "Cantidad a pedir"))

    for articulo in inventario:
        codigo = articulo[0]
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]

        cantidad = calcular_cantidad_pedir(stock_actual, stock_minimo)

        print("{:<10} {:<15} {:<15}".format(codigo, nombre, cantidad))


# Ejecucion del programa
mostrar_reabastecimiento()

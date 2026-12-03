# Módulo (función) para calcular la cantidad exacta a pedir
def calcular_reabastecimiento(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    return 0

# Función para llenar la matriz desde el teclado
def crear_inventario():
    matriz = []
    cantidad = int(input("¿Cuántos artículos deseas ingresar? (Mínimo 5): "))
    
    for i in range(cantidad):
        print(f"\n--- Artículo {i + 1} ---")
        codigo = input("Código del artículo: ")
        nombre = input("Nombre del artículo: ")
        stock_actual = int(input("Stock actual: "))
        stock_minimo = int(input("Stock mínimo requerido: "))
        
        matriz.append([codigo, nombre, stock_actual, stock_minimo])
    return matriz

# Función para mostrar la salida solicitada
def generar_reporte(matriz_inventario):
    print("\n=== LISTA DE REABASTECIMIENTO ===")
    for articulo in matriz_inventario:
        nombre = articulo[1]
        pedir = calcular_reabastecimiento(articulo[2], articulo[3])
        print(f"Artículo: {nombre} -> Cantidad a pedir: {pedir}")

# Ejecución principal
inventario = crear_inventario()
generar_reporte(inventario)

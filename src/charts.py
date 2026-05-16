import matplotlib.pyplot as plt

def generar_grafica_ventas_por_producto(ventas, ruta_salida):
    """
    Genera una gráfica de ventas totales por producto
    """
    ventas_por_producto = ventas.groupby("producto")["venta_total"].sum()

    plt.figure(figsize=(8,5))
    ventas_por_producto.plot(kind="bar")
    plt.title("ventas totales por producto")
    plt.xlabel("producto")
    plt.ylabel("ventas en pesos")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(ruta_salida)
    plt.close()

def generar_grafica_ganancias_por_producto(ventas, ruta_salida):
    """
    Genera una gráfica de ganancias por producto
    """
    ganancias_por_producto = ventas.groupby("producto")["ganancia"].sum()

    plt.figure(figsize=(8,5))
    ganancias_por_producto.plot(kind="bar")
    plt.title("Ganancias por producto")
    plt.xlabel("Producto")
    plt.ylabel("Ganancia en pesos")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(ruta_salida)
    plt.close()
    
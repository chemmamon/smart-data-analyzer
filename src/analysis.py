import pandas as pd

def cargar_ventas(ruta_archivo):
    """
    Carga el archivo CSV  de ventas y regresa DataFrame

    """
    try:
        ventas = pd.read_csv(ruta_archivo)
        return ventas
    except FileNotFoundError:
        print(f"Error: No se encontro el archivo {ruta_archivo}")
        return None
    except Exception as error:
        print(f"Ocurrió un error al cargar el archivo: {error}")
        return None

def calcular_metricas(ventas):
    """
    calculo ventas totales, costos y ganancias
    """
    ventas["venta_total"] = ventas["cantidad"] * ventas["precio_unitario"]
    ventas["costo_total"] = ventas["cantidad"] * ventas["costo_unitario"]
    ventas["ganancia"] = ventas["venta_total"] - ventas["costo_total"]
    
    resumen = {
        "venta_total": ventas["venta_total"].sum(),
        "costo_total": ventas["costo_total"].sum(),
        "ganancia_total": ventas["ganancia"].sum(),
        "producto_mas_vendido": ventas.groupby("producto")["cantidad"].sum().idxmax(),
        "producto_mas_rentable": ventas.groupby("producto")["ganancia"].sum().idxmax(),
    }
    return ventas,resumen



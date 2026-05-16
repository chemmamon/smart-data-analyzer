from analysis import cargar_ventas, calcular_metricas
from charts import (
    generar_grafica_ventas_por_producto,
    generar_grafica_ganancias_por_producto,
)
from ai_model import (
    preparar_datos_para_modelo,
    entrenar_modelo_ventas,
    predecir_venta_futura,
)


def main():
    ruta_archivo = "data/ventas.csv"

    ventas = cargar_ventas(ruta_archivo)

    if ventas is None:
        return

    ventas, resumen = calcular_metricas(ventas)

    print("=== Datos cargados ===")
    print(ventas)

    print("\n=== Resumen ===")
    print(f"Venta total: ${resumen['venta_total']}")
    print(f"Costo total: ${resumen['costo_total']}")
    print(f"Ganancia total: ${resumen['ganancia_total']}")
    print(f"Producto más vendido: {resumen['producto_mas_vendido']}")
    print(f"Producto más rentable: {resumen['producto_mas_rentable']}")

    generar_grafica_ventas_por_producto(
        ventas,
        "charts/ventas_por_producto.png"
    )

    generar_grafica_ganancias_por_producto(
        ventas,
        "charts/ganancias_por_producto.png"
    )

    print("\nGráficas generadas correctamente en la carpeta charts/")

    x, y, ventas_por_dia = preparar_datos_para_modelo(ventas)
    modelo = entrenar_modelo_ventas(x, y)

    siguiente_dia = len(ventas_por_dia) + 1
    prediccion = predecir_venta_futura(modelo, siguiente_dia)

    print("\n=== Predicción con IA básica ===")
    print(f"Día a predecir: {siguiente_dia}")
    print(f"Venta estimada para el siguiente día: ${prediccion:.2f}")


if __name__ == "__main__":
    main()
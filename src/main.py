from analysis import cargar_ventas, calcular_metricas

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

if __name__ == "__main__":
    main()
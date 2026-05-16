import pandas as pd
from sklearn.linear_model import LinearRegression


def preparar_datos_para_modelo(ventas):
    """
    Prepara los datos para entrenar un modelo simple de predicción.
    Agrupa las ventas por fecha y calcula la venta total diaria.
    """
    ventas_por_dia = ventas.groupby("fecha")["venta_total"].sum().reset_index()

    ventas_por_dia["fecha"] = pd.to_datetime(ventas_por_dia["fecha"])
    ventas_por_dia["dia_numero"] = range(1, len(ventas_por_dia) + 1)

    x = ventas_por_dia[["dia_numero"]]
    y = ventas_por_dia["venta_total"]

    return x, y, ventas_por_dia


def entrenar_modelo_ventas(x, y):
    """
    Entrena un modelo de regresión lineal para predecir ventas.
    """
    modelo = LinearRegression()
    modelo.fit(x, y)

    return modelo


def predecir_venta_futura(modelo, dia_numero):
    """
    Predice la venta total para un día futuro.
    """
    prediccion = modelo.predict([[dia_numero]])
    return prediccion[0]
import pandas as pd

# CARGA DE DATOS

ventas = pd.read_csv("ventas_pos.csv")
clientes = pd.read_csv("clientes_crm.csv")
productos = pd.read_csv("productos_erp.csv")
ventas_online = pd.read_csv("ventas_online.csv")

# JSON
eventos = pd.read_json("eventos_app.json")

# XML
logistica = pd.read_xml("logistica.xml")

# LIMPIEZA DE DATOS

ventas = ventas.drop_duplicates()
clientes = clientes.drop_duplicates()
productos = productos.drop_duplicates()

# Revisar nulos
print("Valores nulos:")
print(ventas.isnull().sum())

# UNIR INFO

ventas_clientes = pd.merge(
    ventas,
    clientes,
    on="id_cliente",
    how="inner"
)

ventas_completas = pd.merge(
    ventas_clientes,
    productos,
    on="id_producto",
    how="inner"
)

# CREAR MÉTRICAS

ventas_completas["total_venta"] = (
    ventas_completas["cantidad"] *
    ventas_completas["precio_unitario"]
)

# MOSTRAR RESULTADOS

print("\nVENTAS COMPLETAS")
print(ventas_completas)

print("\nTOTAL DE VENTAS")
print(ventas_completas["total_venta"].sum())

print("\nVENTAS POR CIUDAD")
print(
    ventas_completas.groupby("ciudad")["total_venta"].sum()
)

print("\nEVENTOS APP")
print(eventos.head())

print("\nLOGISTICA")
print(logistica.head())
import streamlit as st
import pandas as pd
from datetime import date


st.title("🛒 TIENDA DE ELECTRODOMÉSTICOS - Edwin Godoy")
st.subheader("Examen I Parcial")

st.divider()


productos = [
    {"Producto": "Refrigeradora", "Precio": 18500, "Categoría": "Cocina"},
    {"Producto": "Lavadora", "Precio": 15000, "Categoría": "Hogar"},
    {"Producto": "Microondas", "Precio": 4200, "Categoría": "Cocina"},
    {"Producto": "Licuadora", "Precio": 1800, "Categoría": "Cocina"},
    {"Producto": "Aire Acondicionado", "Precio": 22000, "Categoría": "Climatización"},
    {"Producto": "Plancha", "Precio": 1200, "Categoría": "Hogar"},
    {"Producto": "Televisor", "Precio": 16000, "Categoría": "Entretenimiento"},
    {"Producto": "Cafetera", "Precio": 2500, "Categoría": "Cocina"}
]

df_productos = pd.DataFrame(productos)


st.header("🔍 Catálogo de Productos")

precio_max = st.slider(
    "Filtrar por precio máximo",
    min_value=1000,
    max_value=25000,
    value=25000,
    step=500
)

df_filtrado = df_productos[df_productos["Precio"] <= precio_max]

st.dataframe(df_filtrado, use_container_width=True)

producto_seleccionado = st.selectbox(
    "Selecciona un producto",
    df_filtrado["Producto"]
)

producto_info = df_productos[df_productos["Producto"] == producto_seleccionado].iloc[0]

precio_unitario = producto_info["Precio"]
categoria = producto_info["Categoría"]

cantidad = st.number_input(
    "Cantidad",
    min_value=1,
    max_value=20,
    value=1
)

subtotal_producto = precio_unitario * cantidad


st.subheader("🧾 Resumen del Producto")

st.write(f"**Producto:** {producto_seleccionado}")
st.write(f"**Categoría:** {categoria}")
st.write(f"**Precio unitario:** L. {precio_unitario:,.2f}")
st.write(f"**Cantidad:** {cantidad}")
st.write(f"**Subtotal:** L. {subtotal_producto:,.2f}")

st.divider()

st.header("👤 Datos del Cliente")

nombre_cliente = st.text_input("Nombre del cliente")
identidad = st.text_input("RTN / Identidad")
fecha_factura = st.date_input("Fecha", value=date.today())

st.divider()

st.header("💰 Resumen de Facturación")

isv = subtotal_producto * 0.15
total_pagar = subtotal_producto + isv

factura = {
    "Producto": [producto_seleccionado],
    "Cantidad": [cantidad],
    "Precio Unitario": [precio_unitario],
    "Subtotal": [subtotal_producto]
}

df_factura = pd.DataFrame(factura)

st.table(df_factura)

st.write(f"**Subtotal General:** L. {subtotal_producto:,.2f}")
st.write(f"**ISV (15%):** L. {isv:,.2f}")
st.write(f"### **Total a Pagar:** L. {total_pagar:,.2f}")


if nombre_cliente and identidad:
    st.success(" Factura generada correctamente")
else:
    st.warning(" Complete los datos del cliente para finalizar")

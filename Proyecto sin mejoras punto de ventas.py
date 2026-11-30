import tkinter as tk
from tkinter import messagebox

# Crear ventana
ventana = tk.Tk()
ventana.title("Cafetería La Vega")
ventana.geometry("900x1500")
ventana.config(bg="#F5E6D3")

# Lista de productos y precios
productos = {
    "Café americano": 30,
    "Capuchino": 45,
    "Latte": 45,
    "Frappé": 60,
    "Chocolate": 40,
    "Pastel": 55,
    "Galleta": 20,
    "Sándwich": 55,
    "Helado": 35,
}

# Variable para guardar el total
total = 0

# Función para agregar productos
def agregar_producto(nombre, precio):
    global total

    lista.insert(tk.END, nombre + " - $" + str(precio))

    total = total + precio

    etiqueta_total.config(text="Total: $" + str(total))


# Función para limpiar la compra
def limpiar():
    global total

    lista.delete(0, tk.END)
    total = 0

    etiqueta_total.config(text="Total: $0")


# Título
titulo = tk.Label(
    ventana,
    text="CAFETERÍA LA VEGA",
    font=("Arial", 20, "bold"),
    bg="#F5E6D3",
    fg="#593B2C"
)
titulo.pack(pady=20)

# Subtítulo
subtitulo = tk.Label(
    ventana,
    text="Selecciona tus productos",
    font=("Arial", 12),
    bg="#F5E6D3"
)
subtitulo.pack()

# Crear botones de productos
for nombre, precio in productos.items():

    boton = tk.Button(
        ventana,
        text=nombre + " - $" + str(precio),
        width=25,
        command=lambda n=nombre, p=precio: agregar_producto(n, p)
    )

    boton.pack(pady=3)

# Lista de compra
lista = tk.Listbox(ventana, width=40, height=8)
lista.pack(pady=15)

# Mostrar total
etiqueta_total = tk.Label(
    ventana,
    text="Total: $0",
    font=("Arial", 16, "bold"),
    bg="#F5E6D3",
    fg="#593B2C"
)
etiqueta_total.pack(pady=10)

# Botón para limpiar
boton_limpiar = tk.Button(
    ventana,
    text="Limpiar compra",
    command=limpiar,
    bg="#593B2C",
    fg="white"
)
boton_limpiar.pack(pady=10)

# Mantener abierta la ventana
ventana.mainloop()

import tkinter as tk
from tkinter import messagebox

# CREAR VENTANA PRINCIPAL
ventana = tk.Tk()
ventana.title("Cafetería La Vega")
ventana.geometry("600x900")
ventana.config(bg="#E6E6E4")

# PRODUCTOS Y PRECIOS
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
    "Pizza": 50,
    "Croissant": 30
}

# VARIABLES
total = 0
numero_venta = 0
ventas = []
dinero_vendido = 0


# AGREGAR PRODUCTOS
def agregar_producto(nombre, precio):
    global total

    lista.insert(tk.END, nombre + " - $" + str(precio))

    total += precio

    etiqueta_total.config(text="Total: $" + str(total))


# CALCULAR CAMBIO
def calcular_cambio():
    try:
        pago = float(caja_pago.get())

        if total == 0:
            messagebox.showwarning(
                "Aviso",
                "Primero agrega productos."
            )
            return

        if pago < total:
            messagebox.showerror(
                "Error",
                "El dinero no es suficiente."
            )
            return

        cambio = pago - total

        etiqueta_cambio.config(
            text="Cambio: $" + format(cambio, ".2f")
        )

    except ValueError:
        messagebox.showerror(
            "Error",
            "Introduce una cantidad válida."
        )


# LIMPIAR COMPRA
def limpiar():
    global total

    lista.delete(0, tk.END)

    total = 0

    etiqueta_total.config(text="Total: $0")
    etiqueta_cambio.config(text="Cambio: $0")

    caja_pago.delete(0, tk.END)


# FINALIZAR VENTA
def finalizar_venta():
    global total, numero_venta, dinero_vendido

    try:
        pago = float(caja_pago.get())

        if total == 0:
            messagebox.showwarning(
                "Compra vacía",
                "Agrega productos antes de finalizar."
            )
            return

        if pago < total:
            messagebox.showerror(
                "Pago insuficiente",
                "El dinero recibido no alcanza."
            )
            return

        cambio = pago - total

        # GUARDAR PRODUCTOS
        productos_comprados = lista.get(0, tk.END)

        # REGISTRAR VENTA
        numero_venta += 1

        venta = {
            "numero": numero_venta,
            "productos": productos_comprados,
            "total": total,
            "pago": pago,
            "cambio": cambio
        }

        ventas.append(venta)

        # ACTUALIZAR DINERO VENDIDO
        dinero_vendido += total

        etiqueta_ventas.config(
            text="Ventas realizadas: " + str(numero_venta)
        )

        etiqueta_dinero.config(
            text="Dinero vendido: $" + format(dinero_vendido, ".2f")
        )

        # MOSTRAR TICKET
        mensaje = (
            "VENTA FINALIZADA\n\n"
            + "Número de venta: " + str(numero_venta) + "\n"
            + "Total: $" + format(total, ".2f") + "\n"
            + "Pago recibido: $" + format(pago, ".2f") + "\n"
            + "Cambio: $" + format(cambio, ".2f") + "\n\n"
            + "¡Gracias por su compra!"
        )

        messagebox.showinfo("Ticket de compra", mensaje)

        # PREPARAR NUEVA COMPRA
        limpiar()

    except ValueError:
        messagebox.showerror(
            "Error",
            "Introduce correctamente el dinero recibido."
        )


# VER HISTORIAL DE VENTAS
def ver_historial():

    historial = tk.Toplevel(ventana)
    historial.title("Historial de ventas")
    historial.geometry("650x550")
    historial.config(bg="#F5E6D3")

    # MOSTRAR VENTANA AL FRENTE
    historial.transient(ventana)
    historial.grab_set()
    historial.lift()
    historial.focus_force()

    titulo_historial = tk.Label(
        historial,
        text="HISTORIAL DE VENTAS",
        font=("Arial", 20, "bold"),
        bg="#F5E6D3",
        fg="#593B2C"
    )
    titulo_historial.pack(pady=15)

    # ÁREA DE TEXTO
    area = tk.Text(
        historial,
        width=72,
        height=25,
        font=("Arial", 10)
    )
    area.pack(padx=10, pady=10)

    # COMPROBAR VENTAS
    if len(ventas) == 0:

        area.insert(
            tk.END,
            "NO HAY VENTAS REGISTRADAS TODAVÍA.\n\n"
            "Realiza una compra y presiona FINALIZAR VENTA."
        )

    else:

        for venta in ventas:

            area.insert(
                tk.END,
                "VENTA #" + str(venta["numero"]) + "\n"
            )

            area.insert(tk.END, "Productos:\n")

            for producto in venta["productos"]:
                area.insert(tk.END, "  " + producto)

            area.insert(
                tk.END,
                "Total: $" + format(venta["total"], ".2f") + "\n"
            )

            area.insert(
                tk.END,
                "Pago recibido: $" + format(venta["pago"], ".2f") + "\n"
            )

            area.insert(
                tk.END,
                "Cambio: $" + format(venta["cambio"], ".2f") + "\n"
            )

            area.insert(
                tk.END,
                "------------------------------------------\n\n"
            )

        area.insert(tk.END, "\nRESUMEN DE VENTAS\n")

        area.insert(
            tk.END,
            "Cantidad de ventas: " + str(numero_venta) + "\n"
        )

        area.insert(
            tk.END,
            "Dinero total vendido: $" + format(dinero_vendido, ".2f")
        )

    # BLOQUEAR EDICIÓN
    area.config(state="disabled")

    # BOTÓN CERRAR
    boton_cerrar = tk.Button(
        historial,
        text="CERRAR HISTORIAL",
        command=historial.destroy,
        bg="#593B2C",
        fg="white",
        font=("Arial", 11, "bold"),
        width=22
    )
    boton_cerrar.pack(pady=10)


# ENCABEZADO
encabezado = tk.Frame(
    ventana,
    bg="#F5E6D3",
    height=80
)
encabezado.pack(fill="x", pady=10)

# TÍTULO CENTRADO
titulo = tk.Label(
    encabezado,
    text="CAFETERÍA LA VEGA",
    font=("Broadway", 25, "bold"),
    bg="#F5E6D3",
    fg="#593B2C"
)
titulo.place(relx=0.5, rely=0.5, anchor="center")

# BOTÓN HISTORIAL ARRIBA A LA DERECHA
boton_historial = tk.Button(
    encabezado,
    text="HISTORIAL",
    command=ver_historial,
    bg="#795548",
    fg="white",
    font=("Arial", 10, "bold")
)
boton_historial.place(relx=0.98, rely=0.5, anchor="e")


# SUBTÍTULO
subtitulo = tk.Label(
    ventana,
    text="Selecciona tus productos",
    font=("Arial", 13),
    bg="#E6E6E4"
)
subtitulo.pack(pady=5)


# BOTONES DE PRODUCTOS
for nombre, precio in productos.items():

    boton = tk.Button(
        ventana,
        text=nombre + " - $" + str(precio),
        width=25,
        command=lambda n=nombre, p=precio: agregar_producto(n, p)
    )

    boton.pack(pady=3)


# LISTA DE COMPRA
etiqueta_lista = tk.Label(
    ventana,
    text="Productos seleccionados:",
    font=("Arial", 12, "bold"),
    bg="#E6E6E4"
)
etiqueta_lista.pack(pady=5)

lista = tk.Listbox(
    ventana,
    width=40,
    height=5
)
lista.pack(pady=5)


# TOTAL
etiqueta_total = tk.Label(
    ventana,
    text="Total: $0",
    font=("Arial", 18, "bold"),
    bg="#F5E6D3",
    fg="#593B2C"
)
etiqueta_total.pack(pady=10)


# DINERO RECIBIDO
etiqueta_pago = tk.Label(
    ventana,
    text="Dinero recibido:",
    font=("Arial", 12),
    bg="#E6E6E4"
)
etiqueta_pago.pack()

caja_pago = tk.Entry(
    ventana,
    font=("Arial", 14),
    justify="center"
)
caja_pago.pack(pady=5)


# BOTÓN CALCULAR CAMBIO
boton_cambio = tk.Button(
    ventana,
    text="CALCULAR CAMBIO",
    command=calcular_cambio,
    bg="#4CAF50",
    fg="white",
    font=("Arial", 10, "bold"),
    width=22
)
boton_cambio.pack(pady=5)


# MOSTRAR CAMBIO
etiqueta_cambio = tk.Label(
    ventana,
    text="Cambio: $0",
    font=("Arial", 18, "bold"),
    bg="#F5E6D3",
    fg="#593B2C"
)
etiqueta_cambio.pack(pady=5)


# BOTÓN FINALIZAR VENTA
boton_finalizar = tk.Button(
    ventana,
    text="FINALIZAR VENTA",
    command=finalizar_venta,
    bg="#4CAF50",
    fg="white",
    font=("Arial", 11, "bold"),
    width=22
)
boton_finalizar.pack(pady=5)


# BOTÓN LIMPIAR
boton_limpiar = tk.Button(
    ventana,
    text="LIMPIAR COMPRA",
    command=limpiar,
    bg="#593B2C",
    fg="white",
    font=("Arial", 11, "bold"),
    width=22
)
boton_limpiar.pack(pady=5)


# ESTADÍSTICAS
etiqueta_ventas = tk.Label(
    ventana,
    text="Ventas realizadas: 0",
    font=("Arial", 12, "bold"),
    bg="#E6E6E4"
)
etiqueta_ventas.pack(pady=5)

etiqueta_dinero = tk.Label(
    ventana,
    text="Dinero vendido: $0",
    font=("Arial", 12, "bold"),
    bg="#E6E6E4"
)
etiqueta_dinero.pack(pady=5)


# MANTENER VENTANA ABIERTA
ventana.mainloop()



import tkinter as tk
from tkinter import messagebox

from backend import (
    mostrar_productos,
    comprar_producto,
    agregar_producto,
    eliminar_producto,
    buscar_producto
)

ventana = tk.Tk()

ventana.title("Tienda Virtual")

ventana.geometry("650x600")


# ---------------- ENTRADAS ----------------

tk.Label(ventana, text="Código").pack()

codigo = tk.Entry(ventana)
codigo.pack()

tk.Label(ventana, text="Nombre").pack()

nombre = tk.Entry(ventana)
nombre.pack()

tk.Label(ventana, text="Precio").pack()

precio = tk.Entry(ventana)
precio.pack()

tk.Label(ventana, text="Cantidad").pack()

cantidad = tk.Entry(ventana)
cantidad.pack()


# ---------------- ÁREA DE TEXTO ----------------

lista = tk.Text(ventana, width=75, height=15)
lista.pack(pady=10)


def actualizar():

    lista.delete("1.0", tk.END)

    lista.insert(tk.END, mostrar_productos())


# ---------------- BOTONES ----------------

def comprar():

    try:

        respuesta = comprar_producto(
            codigo.get(),
            int(cantidad.get())
        )

        messagebox.showinfo("Compra", respuesta)

        actualizar()

    except:

        messagebox.showerror("Error", "Cantidad incorrecta")


def agregar():

    try:

        respuesta = agregar_producto(
            codigo.get(),
            nombre.get(),
            float(precio.get()),
            int(cantidad.get())
        )

        messagebox.showinfo("Agregar", respuesta)

        actualizar()

    except:

        messagebox.showerror("Error", "Datos incorrectos")


def eliminar():

    respuesta = eliminar_producto(codigo.get())

    messagebox.showinfo("Eliminar", respuesta)

    actualizar()


def buscar():

    respuesta = buscar_producto(codigo.get())

    messagebox.showinfo("Buscar", respuesta)


# ---------------- BOTONES ----------------

tk.Button(
    ventana,
    text="Comprar",
    command=comprar
).pack(pady=3)

tk.Button(
    ventana,
    text="Agregar",
    command=agregar
).pack(pady=3)

tk.Button(
    ventana,
    text="Eliminar",
    command=eliminar
).pack(pady=3)

tk.Button(
    ventana,
    text="Buscar",
    command=buscar
).pack(pady=3)


actualizar()

ventana.mainloop()
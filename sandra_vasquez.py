import tkinter as tk
from tkinter import messagebox

#Creando la ventana
ventana = tk.Tk()
ventana.title("Creado por Sandra")
ventana.geometry("1500x1000")
ventana.config(bg="#282330") 

#Resultado
def correcto():
    messagebox.showinfo(
        "Resultado", "¡FELICIDADES! Ustes ha elegido la respuesta correcta"
    )
def incorrecto():
    messagebox.showinfo(
        "Resultado", "Lo siento, Usted ha elegido la respuesta incorrecta"
    )

#Creando texto
texto_ventana = tk.Label(
    ventana,
    text="Supernovas",
    font=("Arial", 30),
    fg="White",
    bg="#775481",
    width=220,
    height=3,
    pady=2,
    padx=2,
    anchor="center",
    relief="raised",
    borderwidth=10,
    cursor="hand2"
)
texto_ventana.pack()

texto_informacion = tk.Label(
    ventana,
    text= "Las supernovas son una de las explosiones mas poderosas del universo. Ocurren cuando la vida de una estrella llega a su fin y liberan una enorme cantidad de energia",
    font=("Times New Roman", 30),
    fg="White",
    bg="#282330",
    wraplength=400,
    justify="left"
)
texto_informacion.place(x=60, y=200)

#Creando botones
btn = tk.Button(
  ventana, 
  text="Verdadero", 
  command=correcto,
  font=("Calibri", 20), 
  fg="White", 
  bg="#57048F",
  width=30,
  height=2,
  pady=1,
  padx=1,
  relief="raised",
  justify="right"
  )
btn.place(x=700, y= 250)

btn = tk.Button(
  ventana, 
  text="Falso", 
  command=incorrecto,
  font=("Calibri", 20), 
  fg="White", 
  bg="#57048F",
  width=30,
  height=2,
  pady=1,
  padx=1,
  relief="raised",
  justify="right"
  )
btn.place(x=700, y= 400)




ventana.mainloop()
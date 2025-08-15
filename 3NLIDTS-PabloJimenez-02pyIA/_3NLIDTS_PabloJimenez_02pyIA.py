import tkinter as tk
from tkinter import ttk

# Función para obtener el nombre del usuario
def obtener_nombre():
    nombre_usuario = entrada.get()
    if nombre_usuario:
        lbl_resultado.config(text=f"¡Hola, {nombre_usuario}!", foreground="#2E8B57")  # Verde mar
    else:
        lbl_resultado.config(text="Por favor, ingresa tu nombre.", foreground="#FF6347")  # Rojo tomate

# Crear la ventana principal
ventana = tk.Tk()
ventana.title("SALUDO XD")
ventana.geometry("300x280")
ventana.configure(bg="#E0FFFF")  # Azul claro

# Estilo para los widgets ttk
style = ttk.Style()
style.theme_use('clam')  # Un tema moderno
style.configure('TLabel', background="#E0FFFF", font=('Helvetica', 12))
style.configure('TEntry', font=('Calibri', 11))
style.configure('TButton', font=('Arial', 10, 'bold'), background="#4682B4", foreground="white")

# Crear un Frame para un mejor diseño
frame = ttk.Frame(ventana, padding="30", style='TFrame')
frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

# Título de la interfaz
lbl_titulo = ttk.Label(frame, text="¿Cuál es tu nombre?", font=('Arial Black', 16), background="#E0FFFF")
lbl_titulo.grid(row=0, column=0, pady=15)

# Campo de entrada de texto
entrada = ttk.Entry(frame, width=35)
entrada.grid(row=1, column=0, pady=10)
entrada.focus() # Colocar el cursor en el campo de entrada al iniciar

# Botón para confirmar
boton = ttk.Button(frame, text="Aceptar", command=obtener_nombre)
boton.grid(row=2, column=0, pady=15)

# Etiqueta para mostrar el resultado
lbl_resultado = ttk.Label(frame, text="", font=('Segoe UI', 13, 'italic'), background="#E0FFFF")
lbl_resultado.grid(row=3, column=0, pady=15)

# Iniciar el bucle principal de la aplicación
ventana.mainloop()
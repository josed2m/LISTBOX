# ==============================
# IMPORTACIÓN DE LIBRERÍAS
# ==============================

import tkinter as tk  # Importamos la librería tkinter para crear interfaces gráficas
from tkinter import messagebox  # Importamos messagebox para mostrar ventanas emergentes


# ==============================
# FUNCIONES DEL PROGRAMA
# ==============================

def agregar_producto():
    # Esta función se ejecuta cuando presionamos el botón "Agregar Producto"
    
    producto = entry_producto.get()  
    # Obtiene el texto que el usuario escribió en el Entry
    
    if producto == "":
        # Verifica si el usuario no escribió nada
        
        messagebox.showerror("Error", "Debe ingresar un producto")
        # Muestra una ventana de error
        
        return  # Detiene la función si está vacío
    
    listbox_productos.insert(tk.END, producto)
    # Inserta el producto en el Listbox
    # tk.END significa que lo agrega al final de la lista
    
    entry_producto.delete(0, tk.END)
    # Borra el contenido del Entry después de agregar el producto


def eliminar_producto():
    # Función para eliminar el producto seleccionado
    
    try:
        # Intentamos ejecutar el código (por si no hay selección)
        
        indice = listbox_productos.curselection()[0]
        # curselection() devuelve la posición del elemento seleccionado
        # [0] obtiene el primer elemento seleccionado
        
        producto = listbox_productos.get(indice)
        # Obtiene el texto del producto seleccionado
        
        listbox_productos.delete(indice)
        # Elimina el producto usando su índice
        
        messagebox.showinfo("Eliminado", f"Se eliminó: {producto}")
        # Muestra un mensaje confirmando la eliminación
        
    except:
        # Si ocurre un error (por ejemplo, no seleccionó nada)
        
        messagebox.showerror("Error", "Seleccione un producto para eliminar")


def mostrar_seleccion():
    # Función para mostrar el producto seleccionado
    
    try:
        indice = listbox_productos.curselection()[0]
        # Obtiene el índice seleccionado
        
        producto = listbox_productos.get(indice)
        # Obtiene el texto del producto
        
        messagebox.showinfo("Seleccionado", f"Producto seleccionado:\n{producto}")
        # Muestra el producto seleccionado
        
    except:
        messagebox.showerror("Error", "Seleccione un producto")
        # Muestra error si no hay selección


def mostrar_todos():
    # Función para mostrar todos los productos del Listbox
    
    cantidad = listbox_productos.size()
    # size() devuelve cuántos elementos hay en el Listbox
    
    if cantidad == 0:
        # Si no hay productos
        
        messagebox.showinfo("Lista Vacía", "No hay productos en la lista")
        return
    
    lista_completa = ""
    # Variable para guardar todos los productos
    
    for i in range(cantidad):
        # Recorremos todos los elementos con un ciclo for
        
        lista_completa += f"{i+1}. {listbox_productos.get(i)}\n"
        # get(i) obtiene cada producto por su posición
        # i+1 numera desde 1
        # \n es salto de línea
    
    messagebox.showinfo("Lista de Productos", lista_completa)
    # Mostramos la lista completa en una ventana emergente


def limpiar_lista():
    # Función para borrar todos los elementos del Listbox
    
    listbox_productos.delete(0, tk.END)
    # Elimina desde la posición 0 hasta el final


# ==============================
# CREACIÓN DE LA VENTANA
# ==============================

ventana = tk.Tk()
# Creamos la ventana principal

ventana.title("Listbox - Alex Funez, Jose Martinez")
# Título de la ventana

ventana.geometry("400x450")
# Tamaño de la ventana (ancho x alto)


# ==============================
# COMPONENTES GRÁFICOS
# ==============================

tk.Label(ventana, text="Ejemplo de uso de Listbox", 
         font=("Arial", 14, "bold")).pack(pady=10)
# Creamos un título en la parte superior
# pack() organiza el elemento en la ventana
# pady agrega espacio vertical


tk.Label(ventana, text="Ingrese un producto:").pack()
# Etiqueta para indicar qué debe escribir el usuario


entry_producto = tk.Entry(ventana, width=30)
entry_producto.pack(pady=5)
# Entry es la caja de texto donde el usuario escribe el producto


tk.Button(ventana, text="Agregar Producto", 
          width=20, command=agregar_producto).pack(pady=5)
# Botón que ejecuta la función agregar_producto


listbox_productos = tk.Listbox(ventana, width=40, height=10)
listbox_productos.pack(pady=10)
# Listbox es el componente que almacena y muestra los productos
# width es el ancho
# height es la cantidad visible de elementos


tk.Button(ventana, text="Mostrar Todos", 
          width=20, command=mostrar_todos).pack(pady=5)
# Botón que muestra todos los productos


tk.Button(ventana, text="Eliminar Seleccionado", 
          width=20, command=eliminar_producto).pack(pady=5)
# Botón que elimina el producto seleccionado


tk.Button(ventana, text="Limpiar Lista", 
          width=20, command=limpiar_lista).pack(pady=5)
# Botón que limpia toda la lista


tk.Button(ventana, text="Salir", 
          width=20, command=ventana.destroy).pack(pady=10)
# Botón para cerrar la aplicación


# ==============================
# BUCLE PRINCIPAL
# ==============================

ventana.mainloop()
# Mantiene la ventana abierta y esperando eventos (clics, escritura, etc.)
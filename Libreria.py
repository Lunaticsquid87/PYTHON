import sqlite3
import os

def conectar():
    conexion = sqlite3.connect("Prueba")
    return conexion

conn = conectar()
cursor = conn.cursor()
cursor.execute("""
            
        CREATE TABLE IF NOT EXISTS libros (
               nombre TEXT NOT NULL,
               numero_de_paginas INTEGER NOT NULL,
               PRECIO INTEGER NOT NULL)""")


def agregar_producto(nombre, numero_de_paginas, PRECIO):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO libros (nombre, numero_de_paginas, PRECIO) VALUES (?, ?, ?)",
                    (nombre, numero_de_paginas, PRECIO))
    
    conn.commit()
    conn.close()


def ver_inventario():
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM libros")
    productos = cursor.fetchall()
    print()
    print()
    print()
    for i in productos:
        print(f"""-NOMBRE DEL LIBRO: {i[0]} 
                  -PAGINAS:{i[1]}
                  -PRECIO: {i[2]}""")
    conn.close()


def agregar_personalizado():
    libro = input("¿QUE LIBRO QUIERES AÑADIR?  ").capitalize()
    paginas = input(str("¿CUANTAS PAGINAS TIENE?  "))
    precio = input(str("¿CUANTO CUESTA?  "))
    agregar_producto(libro, paginas, precio)
    


def eliminar_todo():
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM libros")
    conn.commit()
    conn.close()

def buscar_nombre():
    filtrado_nombre = input("¿Que libro buscas? ")
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM libros WHERE nombre = ?", (filtrado_nombre,))
    resultado = cursor.fetchall()
    if resultado:
     for i in resultado:
        print(f"""Aqui esta:
            NOMBRE:   {i[0]} 
            PAGINAS:  {i[1]}
            PRECIO:   {i[2]}       """)
    else:
       print("¡Ese libro no esta en tu libreria!")    


def modificar_libros():
   nombre_viejo = input("¿Que libro deseas cambiarle el nombre? ")
   nombre_nuevo = input("¿Y cual es el nuevo nombre? ")
   conn = conectar()
   cursor = conn.cursor()
   cursor.execute("UPDATE libros SET nombre = ? WHERE nombre = ? ", (nombre_nuevo, nombre_viejo,))  
   print(f"Listo ahora el nuevo nombre de {nombre_viejo} es {nombre_nuevo}")
   conn.commit()
   conn.close()     

def eliminar_libro():
   try:
    libro = input("¿Que libro quieres eliminar? ")
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM libros WHERE nombre = ?", (libro,))
    print(f"¡Listo el libro {libro} ha sido eliminado!")
    conn.commit()
    conn.close()
   except:
       print("¡Ese libro no esta guardado!")
      




while True:
    respuesta = input("""¿Que deseas hacer el dia de hoy?
           1- Agregar libro 
           2- Ver lista de libros pendientes     
           3- Buscar por nombre
           4- Eliminar libro
           5- Modificar nombre de libro                                        """)
    if respuesta == "1":
         agregar_personalizado()
    elif respuesta == "2":
         ver_inventario()
    elif respuesta == "3":
         buscar_nombre()
    elif respuesta == "4":
        eliminar_libro()     
    elif respuesta == "5":
        modificar_libros()    
    else:
         print("Digita una opcion valida")        
    
    pregunta = input("¿Desea realizar otra cosa? y/n  ")
    if pregunta ==  "y":
      pass
    elif pregunta == "n":
      os.system("cls")
      break
   

   
    
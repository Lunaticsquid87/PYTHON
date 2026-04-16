import sqlite3
import os 
import json


def conect_():
    conexion = sqlite3.connect("Tienda")
    return conexion


conn = conect_()
cursor = conn.cursor()
cursor.execute("""
               CREATE TABLE IF NOT EXISTS Tienda (
               id INTEGER PRIMARY KEY AUTOINCREMENT,
               nombre TEXT NOT NULL, cantidad INTEGER NOT NULL,
                precio INTEGER NOT NULL)""")


def mostrar_inventario():
    conn = conect_()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM Tienda")
    inventario = cursor.fetchall()
    lista_json = []

    for i in inventario:
     print(f"""
            ID : #{i[0]}
            NOMBRE DEL PRODUCTO : {i[1]}
            CANTIDAD : {i[2]}
            PRECIO : {i[3]}     """)
     producto = {f"""ID : #{i[0]}
            NOMBRE DEL PRODUCTO : {i[1]}
            CANTIDAD : {i[2]}
            PRECIO : {i[3]}"""}
     lista_json.append(producto)
    conn.close()
    return lista_json
     

def agregar_producto(nombre, cantidad, precio):
   conn = conect_()
   cursor = conn.cursor()
   cursor.execute("INSERT INTO Tienda (nombre, cantidad, precio) VALUES (?, ?, ?)",
                  (nombre, cantidad, precio))
   
   print(f"Listo, el producto {nombre} ha sido añadido a la lista.")
   cursor.fetchall()
   conn.commit()
   cursor.close()


mostrar_inventario()
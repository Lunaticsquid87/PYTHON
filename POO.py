import sqlite3
import os





def conectar():
    conexion = sqlite3.connect("Tienda_De_Tecnologia")
    return conexion

conn = conectar()
cursor = conn.cursor()
cursor.execute("""CREATE TABLE IF NOT EXISTS storage(
               id INTEGER PRIMARY KEY AUTOINCREMENT,
               nombre TEXT NOT NULL,
               precio REAL NOT NULL,
               stock INTEGER NOT NULL
               )
               
               
               """)
conn.commit()

conn = conectar()
cursor = conn.cursor()
cursor.execute("""CREATE TABLE IF NOT EXISTS usuarios(
               id INTEGER PRIMARY KEY AUTOINCREMENT,
               nombre TEXT NOT NULL,
               contraseña REAL NOT NULL)
               
               
               """)
conn.commit()





class Product():
    def __init__(self, id, nombre, precio, stock):
        self.id = id
        self.nombre = nombre
        self.precio = precio
        self.stock = stock
    def vender(self, cantidad):
        if cantidad <= self.stock:
            self.stock -= cantidad
            print(f"Gracias por comprar en nuestra tienda {self.nombre}, vuelva pronto.")
        else:
            print("No hay stock de este producto.")
    
        
        

        
class Especifications():
    def __init__(self, ram, procesador, pulgadas, almacenamiento):
        self.ram = ram
        self.procesador = procesador
        self.pulgadas = pulgadas
        self.almacenamiento = almacenamiento
class client():
    def __init__(self, nombre):
        self.nombre = nombre




class orden():
    def __init__(self, client, lista_productos):
        self.client = client
        self.lista_productos = lista_productos  
        self.total = sum(p.precio for p in lista_productos)



class crud():
    def agregar_usuario(usario, contraseña):
        conn = conectar()
        cursor = conn.cursor()
        cursor.execute("INSERT INTO usuarios (nombre, contraseña) VALUES (?, ?)",
                       (usario, contraseña))
        conn.commit()
        conn.commit()
    def agregar_producto(nombre, precio, stock):
        conn = conectar()
        cursor = conn.cursor()
        cursor.execute("INSERT INTO storage (nombre, precio, stock) VALUES (?, ?, ?)",
                       (nombre, precio, stock))
        conn.commit()
    def mostrar_productos():
        conn = conectar()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM storage")
        productos = cursor.fetchall()
        for i in productos:
            print(f"""ID : {i[0]}
                      NOMBRE : {i[1]}
                      PRECIO : {i[2]}
                      STOCK : {i[3]}""")
    def mostrar_usuarios():
        conn = conectar()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM usuarios")
        usuarios = cursor.fetchall()
        for i in usuarios:
            print(f"""ID : {i[0]}
                      NOMBRE : {i[1]}
                      CONTRASEÑA : {i[2]}""")



# usuario = input("Digite su nombre de usuario")
# contraseña = int(input("Digite su contraseña"))
#agregar = crud.agregar_producto("laptop", 500, 10)

#productos = crud.mostrar_productos()
#agregar_usuario = crud.agregar_usuario("Lwan", 2310)
mostrar_usuarios = crud.mostrar_usuarios()
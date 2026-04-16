import sqlite3
import os
def conect_():
    conexion = sqlite3.connect("datos usuario")
    return conexion

conn = conect_()
cursor = conn.cursor()
cursor.execute("""
               CREATE TABLE IF NOT EXISTS usuarios (
               id INTEGER PRIMARY KEY AUTOINCREMENT,
               usuario TEXT NOT NULL,
               contraseña INTEGER NOT NULL,
               saldo REAL NOT NULL) """)


def add_data(usuario, contraseña, saldo):
    conn = conect_()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO usuarios (usuario, contraseña, saldo) VALUES (?, ?, ?)",
                        (usuario, contraseña, saldo))
    print(f"¡El usuario {usuario} ha sido añadido con exito!")

def add_custom_data():
    user = input("¿Cual es tu nombre de usuario? ")
    password = input("Digita tu contraseña ")
    money = input("¿Cuanto saldo tiene este usario? ")
    conn = conect_()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO usuarios (usuario, contraseña, saldo) VALUES (?, ?, ?)",
                   (user, password, money))    
    print(f"¡El usuario {user}, ha sido añadido con exito!")
    conn.commit()
    conn.close()


def consultar_saldo(nombre):
    conn = conect_()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM usuarios WHERE usuario = ?",
                   (nombre,))
    resultado = cursor.fetchall()
    for i in resultado:
        print(f"Bienvenido, tu saldo actual es de {i[3]}")
   
    


def ver_data():
    conn = conect_()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM usuarios")  
    resultado = cursor.fetchall()  
    print("¡Here is all the data of the users!")
    for i in resultado:
        print(f""" ID = {i[0]}
                   USER NAME = {i[1]}
                   PASSOWRD = {i[2]}
                   BALANCE = {i[3]}
              
             """)
        

def manejo_de_saldo(id):
    conn = conect_()
    cursor = conn.cursor()
    cursor.execute("SELECT saldo FROM usuarios WHERE usuario = ?",
                   (id,))
    resultado = cursor.fetchone()[0]
    saldo_actual = resultado
    pregunta = input("¿Que deseas hacer retirar o depositar? ").lower()
    if pregunta == "retirar":
        monto = float(input("Digita el monto a retirar "))
        if monto > saldo_actual:
          print(f"Fondos insuficientes tu saldo actual es de {saldo_actual}")
          pass
        else:    
           nuevo_saldo = saldo_actual - monto
           print(f"Tu saldo actual es de {nuevo_saldo} ")
           cursor.execute("UPDATE usuarios SET saldo = ? WHERE usuario = ?",
                        (nuevo_saldo, id))    
           conn.commit()
          
    elif pregunta == "depositar":
        monto_deposito = float(input("¿Cuanto deseas depositar? ")) 
        saldo_deposito = saldo_actual + monto_deposito
        print(f"Tu saldo actual es de {saldo_deposito} ")
        cursor.execute("UPDATE usuarios SET saldo = ? WHERE usuario = ?",
                        (saldo_deposito, id))    
        conn.commit()
        
    else:
        print("¡Ingresa una respuesta valida!")    
    conn.close()    

def login():
    nombre = input("Ingrese su nombre de usuario ")
    password = input("Digite su contraseña ")
    conn = conect_()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM usuarios WHERE usuario = ? AND contraseña = ?",
                          (nombre, password))
    resultado = cursor.fetchone()
    conn.close()
    if resultado:
        print(f"Bienvenido {resultado[1]}")
        index = True
    else:
        print("Clave o usuario incorrecto!")
        index = False

    while index == True:
       
    
         print("""
            ¿Que deseas hacer hoy?
            1. Consultar saldo 
            2. Hacer deposito o retiro
            """)
         respuesta = input("")
         if respuesta == "1":
          consultar_saldo(nombre)
          continuacion = input("¿Desea realizar otra accion? y/n " )
          if continuacion == "y":
              pass
          elif continuacion == "n":
              index = False
              os.system("cls")
          else:
              print("¡Digita una opcion valida!")
         elif respuesta == "2":
               manejo_de_saldo(nombre) 
               continuacion = input("¿Desea realizar otra accion? y/n " )
               if continuacion == "y":
                  pass
               elif continuacion == "n":
                  index = False
                  os.system("cls")
               else:
                 print("¡Digita una opcion valida!")   
         else:
             print("Digite una opcion valida!")        
    

        


login()
        

     

     





  


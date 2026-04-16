import requests
import os
import sqlite3

def tipo_de_cambio():
    url = "https://open.er-api.com/v6/latest/USD"
    try:
        data = requests.get(url).json()
        return data["rates"]["CRC"]
    except:
        return 505.0
    
def connect():
    conexion = sqlite3.connect("TIPO DE CAMBIO")
    return conexion
conn = connect()
cursor = conn.cursor()
cursor.execute("""CREATE TABLE IF NOT EXISTS historial (
                    dolares FLOAT NOT NULL,
                   colones FLOAT NOT NULL)""")
    

def guardar_colon(colones):
    conn = connect()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO historial (colones) VALUES (?)",
                   (colones,))
    conn.commit()
    conn.close()

def guardar_dolar(dolares):
    conn = connect()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO historial (dolares) VALUES (?)",
                  (dolares,))   
    conn.commit()
    conn.close() 

def mostrar_historial():
    conn = connect()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM historial")
    resultados = cursor.fetchall()
    for i in resultados:
        print(i)







while True:
    tasa = tipo_de_cambio()
    print(f""" El tipo de cambio actual es de {tasa}, que desea hacer
              1. Dolares a colones
              2. Colones a dolares          """)
    respuesta = input()
    if respuesta == "1":
        usd = float(input("¿Cuanto seria el monto? "))
        crc = usd * tasa
        print(f"El resultado es {crc:,.2f}")
        continuacion = input(("¿Deseas hacer otro cambio? "))
        if continuacion == "y":
            pass
        elif continuacion == "n":
            os.system("cls")
            break


    elif respuesta == "2":
        crc = float(input("Digite su monto en colones "))
        usd = crc / tasa
        print(f"Resultado: {usd:,.2f}")
        continuacion = input(("¿Deseas hacer otro cambio? "))
        if continuacion == "y":
            pass
        elif continuacion == "n":
            os.system("cls")
            break
    else:
        print("¡Digite una opcion valida!")




        
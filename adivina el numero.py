import random
numero = random.randint(1, 100)                                                 #Here i import a library called random so it can choose a number between 1 -100
expresiones_alto = ["Mas alto!!", "Noup, es mas alto", "No señor, mas alto"]
expresiones_bajo = ["Aun mas bajo!", "Noup, mas bajo", "Mas bajo!!"]
intentos = 3

while True:
   try:
    respuesta = int(input("Adivina el numero "))
    if respuesta != numero:
      intentos -= 1                                       #Here i made a function that says if its not the number, the trys will reduce to -1
    if respuesta > numero:
      print(random.choice(expresiones_bajo))
      print("Te quedan ", intentos, "intentos")
    elif respuesta < numero:
      print(random.choice(expresiones_alto))
      print("Te quedan ", intentos, "intentos")
    elif respuesta == numero:
      print("Correcto, has acertado!!!")
      break
    if intentos == 0:
      print("Te has quedado sin vidas, la respuesta era", numero)
      break
   except ValueError:
    print("Ingresa un numero!!")
import random

palabras = ["macbook", "carro", "ventilador", "iphone", "grafica"]

right_answer = random.choice(palabras)

index = 5

palabra = ["-"] * len(right_answer)

print(palabra)









while True:
 letra_1 = input("Ingresa la primera letra de las palabras ").lower()

 if letra_1 == right_answer:
    print("Correcto lo has acertado!")
    break
 elif letra_1 in right_answer:
      print("!Correcto!")
      for i in range(len(right_answer)):
       if right_answer[i] == letra_1:
          palabra[i]= letra_1
 else:
    index -= 1
    print("Incorrecto te quedan", index, "vidas")


 print(palabra)   
 if "-" not in palabra:
    print("!Felicidades, lo has logrado!")
    break    
    
 if index <= 0:
   print("Te has quedado sin vidas, la palabra era: ", right_answer, "intentalo de nuevo")
   break   









print("==========================================")
print("                 MI CALCULADORA")
print("==========================================")

while true:
    print("")
    print("¿Qué operación deseas realizar?")
    print("1.Sumar")
    print("2.restar")
    print("3.salir")
    print("-------------------------------")

    opcion = input("Elige una opción: ")
   
    if opción == "1":
     num1 = input("Ingresa el primer número: ")
     num1 = int(num1)
     num2 = input("Ingrese el segundo número: ")
     num2 = int(num2)
     print("El resultado de la suma es:",num1 + num2)

    elif opción == "2":
       num1 = input("Ingresa el primer número: ")
       num1 = int(num1)
       num2 = input("Ingresa el segundo número: ")
       num2 =int(num2)
       print("El resultado de la resta es:",num1-num2)

    elif opción == "3":
    print("!Gracias por usar la calculadora¡")
    break

else:
   print("opcion incorrecta. Intenta nuevamente.")



   print("===========================================")
   print("            ¡HASTA PRONTO!") 
   print("===========================================")
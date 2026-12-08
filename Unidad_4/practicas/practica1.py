def operaciones():
    print("calculadora basica")
try:
    numero1=float(input("introduce el primer numero"))
    numero2=float(input("introduce el segundo numero"))
    numero3=float(input("introduce el segundo numero"))
    numero4=float(input("introduce el segundo numero"))
    print("/n1:suma")
    print("/n2:resta")
    print("/n3:multiplicacion")
    print("/n4:division")

    opcion=int(input("el resultado de la operacion es"))

    if opcion==1:
    resultado=numero1+numero2
    elif opcion==2:
        resultado=numero1-numero2
    elif opcion==3:
        resultado=numero1*numero2
    
    elif opcion==4:
        resultado=numero1/numero2
    else: 
    raise ValueError("opcion no valida")

 except ValueError:
    print("no se debe introducir texto")
except ZeroDivisionError:
    print("no se puede dividir con otro numero que no sea 30")

else:
    print(f"el resultado={resultado}")
finally:
    ("el programa a finalizar")
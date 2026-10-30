#Cadenas y concatentacion con (+)
cadena1='Hola'
cadena2="Mundo"
multilinea="""Esto es una cadena
de varias lineas"""
print(cadena1 + cadena2 + multilinea)
#Cadenas y repeticion 
eco="ja"*3
print(eco)
#Cambiar una cadena de minuscula a mayuscula
tu_nombre='Daniel'
print(tu_nombre.upper())
#Cambiar una cadena de minuscula a mayuscula
tu_nombre='Daniel'
print(tu_nombre.lower())
#Remplazar texto en una cadena
frase="me gusta programacion"
print(frase.replace("programacion","matematicas"))
#Formato de concatenar cadenas con valores (F-String)
edad=15
nombre="Daniel"
mensaje=f"Hola, me llamo {nombre} y tengo\n{edad}años"
print(mensaje)
#Contar los caracteres de una cadena
texto= "¡felicidades por aun continuar en el CECY!!!"
cantidad_caracteres=len(texto)
print(cantidad_caracteres)
#Comprobar si un texto contiene una plabra
oracion="Aprender python es divertido"
if "java"in oracion:
    print("Encontrado")
else:
    print("no esta")
#Validar contenido de una cadena
ncadena="a1"
print(ncadena.isalpha())#True
print(ncadena.isdigit())#False
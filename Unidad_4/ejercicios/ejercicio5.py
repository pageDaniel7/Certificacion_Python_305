
texto = input("Numero entero:")
try:
    numero= int(texto)
except ValueError:
    print("El dato no es un usuario")
else:
    print(F"el doble es{numero*2}")

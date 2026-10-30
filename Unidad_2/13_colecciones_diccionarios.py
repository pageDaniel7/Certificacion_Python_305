#Creando un dicionario en python
persona={
    "nombre":"Daniel",
    "edad":15,
    "profesion":"Ingenieria",
    "estudiante":False
}
print(persona)
#accediendo a un valor en especifico
print(persona["profesion"])
#Se puede usar el metodo .get() .set
#Es util por q no da error si la clave no existe
print(persona.get("edad"))
#Modificar un valor existente
persona["edad"]=29
print(persona.get("edad"))
#Agregar un par(clave:valor)
persona["ciudad"]="San pepe ranch"
print(persona)
#Reccorrrer un diccionario con un bucle
for clave,valor in persona.items():
    print(f"{clave}:{valor}")
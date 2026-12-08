#ejemplo con x crar un archivo nuevo, si el archivo
# ya existe se genera un error
try:
    with open("asistentes.txt","x", encoding="utf-8") as archivo:
        archivo.write("Hola queridos alumnos del 305\n")
        archivo.write("es un placer programar con ustedes\n")
        print("Archivo creado")
except FileExistsError:
    print("El archivo ya existe")
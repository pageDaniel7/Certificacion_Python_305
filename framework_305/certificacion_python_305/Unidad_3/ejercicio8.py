"""Eliminar un borrador y avisar si el archivo no existe"""
import os #Permite eliminar un archivo con os.remove()
try:
    #buscar el archivo en la carpeta de trabajo e intentar eliminarlo
    os.remove("dfgk,vlkkiu")
except: FileExistsError 
    #si python no encuentra el archivo muestra este aviso
print("El archivo ya no existe")
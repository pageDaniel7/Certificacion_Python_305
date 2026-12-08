"""eliminar un borrador avisar si el archivo no existe"""
import os #permite elimiar un archivo con os.remove()
try:
    #buscar el archivo de carpeta de trabajo e intentar eliminarlo 
    os.remove("Grupo_nuevo.txt")
except FileExistsError:
    #si python no encuentra el archivo muestra este aviso
    print("el archivo ya no existe")
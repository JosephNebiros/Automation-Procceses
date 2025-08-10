import os
import random
import string

def texto_aleatorio(longitud=100):
    return ''.join(random.choices(string.ascii_letters + string.digits + ' ', k=longitud))

def crear_archivo(nombre, longitud_texto=100):
    with open(nombre, 'w', encoding='utf-8') as f:
        f.write(texto_aleatorio(longitud_texto))

if __name__ == "__main__":
    nombre_archivo = input("Nombre del archivo a crear: ")
    longitud = int(input("Longitud del texto aleatorio: "))
    crear_archivo(nombre_archivo, longitud)
    print(f"Archivo '{nombre_archivo}' creado con texto aleatorio.")
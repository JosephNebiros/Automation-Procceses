import os

def run():
    carpeta = "testing"
    palabra_clave = "automatizacion"  # Cambia esto si quieres

    if not os.path.exists(carpeta):
        print(f"La carpeta '{carpeta}' no existe.")
        return

    archivos_txt = [f for f in os.listdir(carpeta) if f.endswith(".txt")]

    encontrados = []

    for archivo in archivos_txt:
        ruta = os.path.join(carpeta, archivo)
        with open(ruta, 'r', encoding='utf-8') as f:
            contenido = f.read()
            if palabra_clave.lower() in contenido.lower():
                encontrados.append(archivo)

    if encontrados:
        print(f"🔍 La palabra clave '{palabra_clave}' fue encontrada en:")
        for nombre in encontrados:
            print(f" - {nombre}")
    else:
        print(f"❌ No se encontró la palabra '{palabra_clave}' en ningún archivo.")

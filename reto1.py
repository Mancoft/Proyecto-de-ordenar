from datetime import datetime
from pathlib import Path
import shutil

CARPETA = Path(__file__).parent
CARPETA_DESCARGAS = CARPETA.parent.parent / "ejemplo" / "descargas"
MODO_PRUEBA = True # True: solo dice lo que haría. False: mueve de verdad
CARPETAS = {
".pdf": "Documentos PDF",
".jpg": "Imágenes",
".jpeg": "Imágenes",
".png": "Imágenes",
".xlsx": "Hojas de cálculo",
".xls": "Hojas de cálculo",
".docx": "Word",
".doc": "Word",
".zip": "Comprimidos",
}
OTROS = "Otros"

def carpeta_de(archivo):
    extension = archivo.suffix.lower()
    return CARPETAS.get(extension, OTROS)

def destino_libre(carpeta, nombre):
    ruta = carpeta / nombre
    numero = 2
    while ruta.exists():
        base = Path(nombre)
        ruta = carpeta / f"{base.stem} ({numero}){base.suffix}"
        numero += 1
    return ruta

def main():
    if MODO_PRUEBA:
        print("MODO PRUEBA: no se mueve nada.")
    cuentas = {}
    for archivo in sorted(CARPETA_DESCARGAS.iterdir()):
        if not archivo.is_file():
            continue
        nombre_carpeta = carpeta_de(archivo)
        fecha = datetime.fromtimestamp(archivo.stat().st_mtime)
        año = str(fecha.year)
        # no necesitamos el nombre de la carpeta sino la ruta entonces hacemos la variable ruta relativa
        ruta_relativa = f"{nombre_carpeta}/{año}"
        cuentas[ruta_relativa] = cuentas.get(ruta_relativa, 0) + 1
        if MODO_PRUEBA:
            print(f"Movería {archivo.name} ({fecha:%d/%m/%Y})"
                f" → {ruta_relativa}/")
        else:
            destino = CARPETA_DESCARGAS / nombre_carpeta / año
            # El parents = true permite que podamos crear carpetas dentro de carpetas al usar pathlist
            destino.mkdir(parents=True, exist_ok=True)
            shutil.move(archivo, destino_libre(destino, archivo.name))
            print(f"Movido {archivo.name} → {ruta_relativa}/")
    total = sum(cuentas.values())
    print(f"\n{total} archivos en {len(cuentas)} carpetas:")
    for ruta_relativa, cantidad in sorted(cuentas.items()):
        print(f" {ruta_relativa}: {cantidad}")

if __name__ == "__main__":
    main()
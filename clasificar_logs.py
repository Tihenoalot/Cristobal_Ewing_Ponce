
import os
import shutil
from pathlib import Path

ORIGEN = Path(r"C:\Users\lucia\OneDrive\Escritorio\LogsClientes")             
DESTINO = Path(r"C:\Users\lucia\OneDrive\Escritorio\LogsClientes\Clasificacion")

MAPA = {
    ".log_app_1": "app_1",
    ".log_app_2": "app_2",
    ".log_app_3": "app_3",
}

def asegurar_carpeta(p: Path):
    p.mkdir(parents=True, exist_ok=True)

def clasificar():
    asegurar_carpeta(DESTINO)
    total, movidos = 0, 0

    for item in ORIGEN.iterdir():
        if item.is_file():
            total += 1
            ext_completa = "".join(item.suffixes)

            if ext_completa in MAPA:
                sub = DESTINO / MAPA[ext_completa]
                asegurar_carpeta(sub)
                destino_final = sub / item.name
                shutil.move(str(item), str(destino_final))
                print(f"[OK] {item.name} → {sub}")
                movidos += 1
            else:
                print(f"[SKIP] {item.name} (ext: {ext_completa})")

    print(f"\nResumen: {movidos}/{total} archivos movidos.")

if __name__ == "__main__":
    if not ORIGEN.exists():
        raise SystemExit(f"La carpeta ORIGEN no existe: {ORIGEN}")
    clasificar()



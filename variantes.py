"""Carga y valida las variantes. Ejecutar directamente para validarlas todas."""
import json
import os
import sys
from pathlib import Path

RAIZ = Path(__file__).parent
VARIANTES = ("basica", "premium")


def leer(nombre):
    return json.loads((RAIZ / "config" / f"{nombre}.json").read_text(encoding="utf-8"))


def validar(activas):
    """Devuelve los errores de una lista de características."""
    modelo = leer("modelo")
    errores = [f"{c} no existe en el modelo" for c in activas if c not in modelo]
    for nombre, regla in modelo.items():
        if regla["obligatoria"] and nombre not in activas:
            errores.append(f"{nombre} es obligatoria")
        if nombre in activas:
            errores += [f"{nombre} requiere {r}" for r in regla["requiere"] if r not in activas]
    return errores


def variante_activa():
    archivo = RAIZ / "VARIANTE"  # solo existe dentro de los paquetes
    return os.environ.get("VARIANTE") or (archivo.read_text().strip() if archivo.exists() else "basica")


def cargar(nombre):
    if nombre not in VARIANTES:
        raise ValueError(f"La variante {nombre} no existe")
    activas = leer(nombre)
    errores = validar(activas)
    if errores:
        raise ValueError(f"{nombre}: {'; '.join(errores)}")
    return activas


if __name__ == "__main__":
    fallo = False
    for v in VARIANTES:
        try:
            print(f"[OK] {v}: {', '.join(cargar(v))}")
        except ValueError as error:
            fallo = True
            print(f"[ERROR] {error}")
    sys.exit(1 if fallo else 0)

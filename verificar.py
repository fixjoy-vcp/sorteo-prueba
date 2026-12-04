#!/usr/bin/env python3
"""Repite el sorteo FixJoy y muestra al ganador. Solo usa la biblioteca estándar de Python 3.

  python3 verificar.py 4821 0937 5512 7740 2068

Los 5 números son las posiciones de la Quiniela indicadas en las bases.
Da el mismo resultado que la página del sorteo.
"""
import csv
import hashlib
import sys
from pathlib import Path

LISTA = Path(__file__).resolve().parent / "participantes.csv"


def leer_lista(ruta):
    with ruta.open(newline="", encoding="utf-8") as f:
        filas = [{"participante": int(r["participante"]), "nombre": r["nombre"],
                  "telefono": r["telefono"], "chances": int(r["chances"])} for r in csv.DictReader(f)]
    # Las chances se reparten en orden de número de participante.
    filas.sort(key=lambda r: r["participante"])
    desde = 1
    for r in filas:
        r["desde"], r["hasta"] = desde, desde + r["chances"] - 1
        desde += r["chances"]
    return filas, desde - 1


def main():
    numeros = sys.argv[1:]
    if len(numeros) != 5 or not all(n.isdigit() and len(n) <= 4 for n in numeros):
        sys.exit(__doc__)
    filas, total = leer_lista(LISTA)
    if total == 0:
        sys.exit("La lista no tiene participantes.")

    semilla = "-".join(n.zfill(4) for n in numeros)
    huella = hashlib.sha256(semilla.encode("utf-8")).hexdigest()
    chance = int(huella, 16) % total + 1
    ganador = next(r for r in filas if r["desde"] <= chance <= r["hasta"])

    print(f"SHA-256 de la lista: {hashlib.sha256(LISTA.read_bytes()).hexdigest()}")
    print(f"Semilla:             {semilla}")
    print(f"SHA-256 semilla:     {huella}")
    print(f"Chances totales:     {total}")
    print(f"Chance ganadora:     {chance}   (SHA-256 % {total} + 1)")
    print(f"GANADOR: participante #{ganador['participante']}  {ganador['nombre']}  {ganador['telefono']}"
          f"  (chances {ganador['desde']} a {ganador['hasta']})")


if __name__ == "__main__":
    main()

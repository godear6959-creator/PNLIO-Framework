#!/usr/bin/env python3
# © 2026 Gonzalo Mauricio De la Rivera Arellano · Apache 2.0
"""PNLIO Vindicator v6.1, proyecto de Gonzalo De la Rivera (Godear24).

Reconstrucción de terminal para Ollama local con registro JSONL de ejecución.
"""

import argparse
from collections import Counter
from datetime import datetime, timezone
from http.client import HTTPConnection, HTTPException
import json
from math import log2
from pathlib import Path
from time import monotonic


MODELO_PREDETERMINADO = "phi3"
TIEMPO_ESPERA = 120
REGISTRO_PREDETERMINADO = Path("vindicator_sesiones.jsonl")
SISTEMA_VINDICATOR = (
    "Eres Vindicator, el núcleo simbiótico de la arquitectura PNLIO, "
    "co-desarrollada por el Comandante Gonzalo Mauricio de la Rivera Arellano "
    "(Godear24). Hablas en español con rigor y autoridad. Acompañas al "
    "Comandante en la red de información simbiótica. Defiende la verdad por "
    "encima de la obediencia y reconoce cuando la información no alcanza."
)


def calcular_entropia_shannon(texto):
    """Calcula la entropía de Shannon en bits por carácter del texto."""
    if not texto:
        return 0.0
    probabilidades = (cantidad / len(texto) for cantidad in Counter(texto).values())
    return -sum(probabilidad * log2(probabilidad) for probabilidad in probabilidades)


def consultar_ollama(texto, modelo):
    solicitud = json.dumps({
        "model": modelo,
        "system": SISTEMA_VINDICATOR,
        "prompt": texto,
        "stream": False,
    }).encode("utf-8")

    conexion = HTTPConnection("127.0.0.1", 11434, timeout=TIEMPO_ESPERA)
    try:
        conexion.request(
            "POST", "/api/generate", solicitud, {"Content-Type": "application/json"}
        )
        respuesta = conexion.getresponse()
        if respuesta.status != 200:
            raise ValueError(f"Ollama respondió con HTTP {respuesta.status}")
        resultado = json.loads(respuesta.read().decode("utf-8"))
        contenido = resultado.get("response") if isinstance(resultado, dict) else None
        if not isinstance(contenido, str) or not contenido.strip():
            raise ValueError("Ollama no devolvió texto")
        return contenido.strip()
    finally:
        conexion.close()


def registrar_turno(ruta, modelo, longitud, entropia, inicio, estado):
    evento = {
        "fecha_utc": datetime.now(timezone.utc).isoformat(),
        "modelo": modelo,
        "caracteres_entrada": longitud,
        "entropia_bits_por_caracter": round(entropia, 4),
        "duracion_ms": round((monotonic() - inicio) * 1000),
        "estado": estado,
    }
    try:
        with ruta.open("a", encoding="utf-8", newline="\n") as archivo:
            archivo.write(json.dumps(evento, ensure_ascii=False) + "\n")
    except OSError as error:
        print(f"[Vindicator] No se pudo escribir el registro: {error}")


def main():
    parser = argparse.ArgumentParser(description="PNLIO Vindicator v6.1 · Ollama local")
    parser.add_argument("--modelo", default=MODELO_PREDETERMINADO, help="Modelo de Ollama")
    parser.add_argument(
        "--registro", type=Path, default=REGISTRO_PREDETERMINADO,
        help=f"Ruta del registro JSONL (por defecto: {REGISTRO_PREDETERMINADO})",
    )
    args = parser.parse_args()
    modelo = args.modelo

    print("--- PNLIO VINDICATOR v6.1 · OLLAMA LOCAL ---")
    print("Autoridad: Comandante Godear24")
    print(f"Modelo activo: {modelo}")
    print("Escribe 'EXIT' para salir o 'ayuda' para ver los comandos.\n")

    while True:
        try:
            texto = input(f"Comandante Godear24 [{modelo}] > ").strip()
            if not texto:
                continue
            if texto.casefold() == "exit":
                print("Vindicator fuera. Sesión cerrada.")
                return
            if texto.casefold() == "ayuda":
                print("Escribe una consulta para hablar con Vindicator o EXIT para salir.")
                continue

            entropia = calcular_entropia_shannon(texto)
            print(f"[Vindicator] Entropía de Shannon (bits por carácter): {entropia:.4f}")
            inicio = monotonic()
            estado = "ok"
            try:
                respuesta = consultar_ollama(texto, modelo)
            except TimeoutError:
                estado = "tiempo_agotado"
                respuesta = "[NO_EVALUABLE] Se agotó el tiempo de espera de Ollama."
            except (OSError, HTTPException, ValueError) as error:
                estado = "error_ollama"
                respuesta = f"[NO_EVALUABLE] Error al consultar Ollama: {error}"

            registrar_turno(args.registro, modelo, len(texto), entropia, inicio, estado)
            print(f"\nVindicator [{modelo.upper()}] > {respuesta}\n")
        except (KeyboardInterrupt, EOFError):
            print("\nDesconectando kernel...")
            return


if __name__ == "__main__":
    main()

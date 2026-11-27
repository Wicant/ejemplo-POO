def leer_numero(mensaje: str) -> int:
    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print("Error: Debe ingresar un número entero válido.")

def leer_texto_actual(etiqueta: str, actual: str) -> str:
    valor = input(f"{etiqueta} [{actual}]: ").strip()
    return valor or actual

from datetime import date

def leer_fecha_actual(etiqueta: str, actual: date) -> date:
    while True:
        valor = input(f"{etiqueta} [{actual.isoformat()}] (AAAA-MM-DD): ").strip()
        if not valor:
            return actual
        try:
            return date.fromisoformat(valor)
        except ValueError:
            print("Fecha inválida. Use el formato AAAA-MM-DD.")

def leer_entero_actual(etiqueta: str, actual: int | None) -> int | None:
    while True:
        valor = input(f"{etiqueta} [{actual}]: ").strip()
        if not valor:
            return actual
        try:
            numero = int(valor)
            if numero < 0:
                raise ValueError
            return numero
        except ValueError:
            print("Ingrese un número entero igual o mayor que cero.")
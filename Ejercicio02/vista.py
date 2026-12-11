import os
from modelo import NOMBRES, LeyOhm


class LeyOhmVista:
    VERDE = "\033[92m"
    ROJO = "\033[91m"
    CIAN = "\033[96m"
    RESET = "\033[0m"

    def limpiar_pantalla(self):
        os.system("cls" if os.name == "nt" else "clear")

    def mostrar_titulo(self):
        print(self.CIAN + "=====================================")
        print("   CALCULADORA DE LA LEY DE OHM")
        print("=====================================" + self.RESET)

    def pedir_magnitud(self):
        print("¿Que magnitud desea calcular?")
        print("1. Voltaje (V)")
        print("2. Corriente (A)")
        print("3. Resistencia (ohm)")
        while True:
            opcion = input("Opcion: ").strip()
            if opcion in ("1", "2", "3"):
                return int(opcion)
            print("Opcion invalida. Elija 1, 2 o 3.")

    # Pide valor y unidad; devuelve el valor en la unidad base
    def pedir_medida(self, magnitud, mensaje):
        print()
        print(f"{mensaje} ({NOMBRES[magnitud]})")

        while True:
            texto = input("Valor: ").replace(",", ".")
            try:
                valor = float(texto)
                if valor > 0:
                    break
            except ValueError:
                pass
            print("Dato invalido. Ingrese un numero mayor que 0.")

        while True:
            unidad = input(f"Unidad ({LeyOhm.unidades_disponibles(magnitud)}): ").strip()
            factor = LeyOhm.obtener_factor(magnitud, unidad)
            if factor is not None:
                return valor * factor
            print("Unidad invalida. Use una de la lista.")

    def mostrar_acierto(self, correcto, unidad):
        print()
        print(self.VERDE + "¡Correcto! Muy bien." + self.RESET)
        print(f"Resultado: {correcto:g} {unidad}")

    def mostrar_error(self, correcto, unidad):
        print()
        print(self.ROJO + "Incorrecto." + self.RESET)
        print(f"El resultado correcto es: {correcto:g} {unidad}")

    def mostrar_mensaje(self, mensaje):
        print(mensaje)

    def preguntar_repetir(self):
        print()
        while True:
            respuesta = input("¿Desea hacer otro calculo? (s/n): ").strip().lower()
            if respuesta in ("s", "n"):
                return respuesta == "s"
            print("Responda s o n.")
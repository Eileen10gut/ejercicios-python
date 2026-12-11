import os


class TemperaturaVista:
    VERDE = "\033[92m"
    ROJO = "\033[91m"
    CIAN = "\033[96m"
    RESET = "\033[0m"

    def limpiar_pantalla(self):
        os.system("cls" if os.name == "nt" else "clear")

    def mostrar_titulo(self):
        print(self.CIAN + "=====================================")
        print("   CONVERSOR CELSIUS A FAHRENHEIT")
        print("=====================================" + self.RESET)

    def pedir_celsius(self):
        while True:
            texto = input("Temperatura en grados Celsius: ").replace(",", ".")
            try:
                return float(texto)
            except ValueError:
                print("Dato invalido. Ingrese un numero.")

    def mostrar_error_cero_absoluto(self):
        print()
        print(self.ROJO + "Error: no existe una temperatura menor a -273,15 grados Celsius (cero absoluto)." + self.RESET)

    def mostrar_resultado(self, celsius, fahrenheit):
        print()
        print("----------- RESULTADO -----------")
        print(f"Celsius:    {celsius:.2f} °C")
        print(self.VERDE + f"Fahrenheit: {fahrenheit:.2f} °F" + self.RESET)

    def preguntar_repetir(self):
        print()
        while True:
            respuesta = input("¿Desea realizar otra conversion? (s/n): ").strip().lower()
            if respuesta in ("s", "n"):
                return respuesta == "s"
            print("Responda s o n.")

    def mostrar_mensaje(self, mensaje):
        print(mensaje)
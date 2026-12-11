import os


class CircuitoLedVista:
    VERDE = "\033[92m"
    ROJO = "\033[91m"
    CIAN = "\033[96m"
    RESET = "\033[0m"

    def limpiar_pantalla(self):
        os.system("cls" if os.name == "nt" else "clear")

    def mostrar_titulo(self):
        print(self.CIAN + "=====================================")
        print("   RESISTENCIA PARA UN LED")
        print("=====================================" + self.RESET)

    def pedir_valor(self, mensaje):
        while True:
            texto = input(mensaje).replace(",", ".")
            try:
                valor = float(texto)
                if valor > 0:
                    return valor
            except ValueError:
                pass
            print("Dato invalido. Ingrese un numero mayor que 0.")

    def mostrar_incoherencia(self):
        print()
        print(self.ROJO + "Error: el voltaje de la fuente debe ser mayor que la caida del LED." + self.RESET)

    def mostrar_resultado(self, resistencia, potencia):
        print()
        print("----------- RESULTADO -----------")
        print(self.VERDE + f"Resistencia necesaria: {resistencia:.2f} ohm" + self.RESET)
        print(f"Potencia en la resistencia: {potencia * 1000:.2f} mW")

    def preguntar_repetir(self):
        print()
        while True:
            respuesta = input("¿Desea hacer otro calculo? (s/n): ").strip().lower()
            if respuesta in ("s", "n"):
                return respuesta == "s"
            print("Responda s o n.")

    def mostrar_mensaje(self, mensaje):
        print(mensaje)
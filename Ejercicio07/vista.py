import os
from modelo import Temporizador


class TemporizadorVista:
    VERDE = "\033[92m"
    ROJO = "\033[91m"
    CIAN = "\033[96m"
    RESET = "\033[0m"

    def limpiar_pantalla(self):
        os.system("cls" if os.name == "nt" else "clear")

    def mostrar_titulo(self):
        print(self.CIAN + "=====================================")
        print("   TEMPORIZADOR PARA ACTIVIDADES")
        print("=====================================" + self.RESET)

    def pedir_segundos(self):
        while True:
            texto = input(f"Segundos para la cuenta regresiva (1 a {Temporizador.MAXIMO}): ").strip()
            try:
                valor = int(texto)
                if Temporizador.es_valido(valor):
                    return valor
            except ValueError:
                pass
            print(self.ROJO + f"Valor invalido. Ingrese un entero entre 1 y {Temporizador.MAXIMO}." + self.RESET)

    def mostrar_numero(self, numero):
        print(numero)

    def mostrar_final(self):
        print()
        print(self.VERDE + "Tiempo finalizado" + self.RESET)

    def preguntar_repetir(self):
        print()
        while True:
            respuesta = input("¿Desea iniciar otra cuenta regresiva? (s/n): ").strip().lower()
            if respuesta in ("s", "n"):
                return respuesta == "s"
            print("Responda s o n.")

    def mostrar_mensaje(self, mensaje):
        print(mensaje)
import os
from modelo import SensorTemperatura, AlarmaTemperatura


class AlarmaVista:
    VERDE = "\033[92m"
    ROJO = "\033[91m"
    CIAN = "\033[96m"
    RESET = "\033[0m"

    def limpiar_pantalla(self):
        os.system("cls" if os.name == "nt" else "clear")

    def mostrar_titulo(self):
        print(self.CIAN + "=====================================")
        print("   SIMULADOR DE ALARMA DE TEMPERATURA")
        print("=====================================" + self.RESET)
        print(f"Limite de seguridad: {AlarmaTemperatura.LIMITE:.0f} grados Celsius")
        print()

    def pedir_temperatura(self):
        while True:
            texto = input("Temperatura simulada del sensor (grados Celsius): ").replace(",", ".")
            try:
                valor = float(texto)
                if SensorTemperatura.es_valida(valor):
                    return valor
                print("Error: no existe una temperatura menor a -273,15 grados Celsius.")
            except ValueError:
                print("Dato invalido. Ingrese un numero.")

    def mostrar_alarma(self, temperatura, exceso):
        print()
        print(self.ROJO + "!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!")
        print("   ALARMA ACTIVADA")
        print("!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!" + self.RESET)
        print(f"Temperatura: {temperatura:.1f} grados Celsius")
        print(f"Supera el limite por {exceso:.1f} grados. Requiere atencion.")

    def mostrar_normal(self, temperatura):
        print()
        print(self.VERDE + "Temperatura normal" + self.RESET)
        print(f"Temperatura: {temperatura:.1f} grados Celsius")

    def preguntar_repetir(self):
        print()
        while True:
            respuesta = input("¿Desea repetir la simulacion? (s/n): ").strip().lower()
            if respuesta in ("s", "n"):
                return respuesta == "s"
            print("Responda s o n.")

    def mostrar_mensaje(self, mensaje):
        print(mensaje)
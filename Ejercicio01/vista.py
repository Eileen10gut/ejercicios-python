import os


class CalculadoraVista:
    VERDE = "\033[92m"
    ROJO = "\033[91m"
    CIAN = "\033[96m"
    RESET = "\033[0m"

    def limpiar_pantalla(self):
        os.system("cls" if os.name == "nt" else "clear")

    def mostrar_titulo(self):
        print(self.CIAN + "=====================================")
        print("   CALCULADORA PARA LA PAPELERIA")
        print("=====================================" + self.RESET)

    def pedir_numero(self, mensaje):
        while True:
            texto = input(mensaje).replace(",", ".")
            try:
                return float(texto)
            except ValueError:
                print("Dato invalido. Ingrese un numero valido.")

    def pedir_operacion(self):
        while True:
            operacion = input("Operacion (+, -, *, /): ").strip()
            if operacion in ("+", "-", "*", "/"):
                return operacion
            print("Operacion invalida. Use +, -, * o /.")

    def pedir_respuesta(self):
        return self.pedir_numero("¿Cual cree que es el resultado? ")

    def mostrar_acierto(self):
        print(self.VERDE + "¡Correcto! Muy bien." + self.RESET)

    def mostrar_error(self, resultado_correcto):
        print(self.ROJO + f"Incorrecto. El resultado correcto es: {resultado_correcto:.2f}" + self.RESET)

    def mostrar_mensaje(self, mensaje):
        print(mensaje)

    def preguntar_repetir(self):
        while True:
            respuesta = input("¿Desea repetir el ejercicio? (s/n): ").strip().lower()
            if respuesta in ("s", "n"):
                return respuesta == "s"
            print("Responda s o n.")
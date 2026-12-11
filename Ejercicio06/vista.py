import os
from modelo import Iluminacion


class IluminacionVista:
    VERDE = "\033[92m"
    ROJO = "\033[91m"
    AMARILLO = "\033[93m"
    AZUL = "\033[94m"
    CIAN = "\033[96m"
    RESET = "\033[0m"

    def limpiar_pantalla(self):
        os.system("cls" if os.name == "nt" else "clear")

    def mostrar_titulo(self):
        print(self.CIAN + "=====================================")
        print("   CLASIFICADOR DE ILUMINACION")
        print("=====================================" + self.RESET)

    def pedir_nivel(self):
        while True:
            texto = input("Nivel de iluminacion del sensor (0 a 100): ").replace(",", ".")
            try:
                valor = float(texto)
                if Iluminacion.es_valido(valor):
                    return valor
            except ValueError:
                pass
            print(self.ROJO + "Valor rechazado. Debe ser un numero entre 0 y 100." + self.RESET)

    def mostrar_resultado(self, nivel, clasificacion, recomendacion):
        colores = {
            "Oscuridad": self.AZUL,
            "Luz moderada": self.VERDE,
            "Mucha luz": self.AMARILLO,
        }
        print()
        print("----------- RESULTADO -----------")
        print(f"Nivel registrado: {nivel:.1f}")
        print(f"Clasificacion:    {colores[clasificacion]}{clasificacion}{self.RESET}")
        print(recomendacion)

    def preguntar_repetir(self):
        print()
        while True:
            respuesta = input("¿Desea registrar otra medicion? (s/n): ").strip().lower()
            if respuesta in ("s", "n"):
                return respuesta == "s"
            print("Responda s o n.")

    def mostrar_mensaje(self, mensaje):
        print(mensaje)
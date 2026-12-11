import os


class PlanAhorroVista:
    VERDE = "\033[92m"
    ROJO = "\033[91m"
    CIAN = "\033[96m"
    RESET = "\033[0m"

    def limpiar_pantalla(self):
        os.system("cls" if os.name == "nt" else "clear")

    def mostrar_titulo(self):
        print(self.CIAN + "=====================================")
        print("   PLANIFICADOR DE AHORRO")
        print("=====================================" + self.RESET)

    def pedir_dinero(self, mensaje):
        while True:
            texto = input(mensaje).replace(",", ".")
            try:
                valor = float(texto)
                if valor > 0:
                    return valor
            except ValueError:
                pass
            print("Dato invalido. Ingrese un numero mayor que 0.")

    def pedir_dias(self, mensaje):
        while True:
            texto = input(mensaje).strip()
            try:
                valor = int(texto)
                if valor > 0:
                    return valor
            except ValueError:
                pass
            print("Dato invalido. Ingrese un numero entero mayor que 0.")

    def mostrar_resultado(self, acumulado, meta, alcanzo, faltante, dia_meta, dias_necesarios):
        print()
        print("----------- RESULTADO -----------")
        print(f"Ahorro acumulado: ${acumulado:,.2f}")
        print(f"Meta:             ${meta:,.2f}")
        print()
        if alcanzo:
            print(self.VERDE + "¡Felicidades! Alcanzaste tu meta." + self.RESET)
            print(f"La meta se cumplio el dia {dia_meta}.")
            print(f"Te sobran ${acumulado - meta:,.2f}.")
        else:
            print(self.ROJO + f"Aun no alcanzas la meta. Te faltan ${faltante:,.2f}." + self.RESET)
            print(f"Necesitas {dias_necesarios} dias en total ahorrando ese valor.")

    def preguntar_repetir(self):
        print()
        while True:
            respuesta = input("¿Desea hacer otro calculo? (s/n): ").strip().lower()
            if respuesta in ("s", "n"):
                return respuesta == "s"
            print("Responda s o n.")

    def mostrar_mensaje(self, mensaje):
        print(mensaje)
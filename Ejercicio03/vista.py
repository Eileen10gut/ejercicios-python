import os


class EstudianteVista:
    VERDE = "\033[92m"
    ROJO = "\033[91m"
    AMARILLO = "\033[93m"
    CIAN = "\033[96m"
    RESET = "\033[0m"

    def limpiar_pantalla(self):
        os.system("cls" if os.name == "nt" else "clear")

    def mostrar_titulo(self):
        print(self.CIAN + "=====================================")
        print("   SISTEMA DE PROMEDIO ACADEMICO")
        print("=====================================" + self.RESET)

    def pedir_nombre(self):
        while True:
            nombre = input("Nombre del estudiante: ").strip()
            if nombre:
                return nombre
            print("El nombre no puede estar vacio.")

    def pedir_nota(self, mensaje):
        while True:
            texto = input(mensaje).replace(",", ".")
            try:
                nota = float(texto)
                if 0 <= nota <= 5:
                    return nota
            except ValueError:
                pass
            print("Dato invalido. Ingrese una nota entre 0 y 5.")

    def mostrar_resultado(self, nombre, promedio, nivel, recomendacion):
        colores = {
            "Bajo": self.ROJO,
            "Basico": self.AMARILLO,
            "Alto": self.VERDE,
            "Superior": self.CIAN,
        }
        print()
        print("----------- RESULTADO -----------")
        print(f"Estudiante: {nombre}")
        print(f"Promedio:   {promedio:.2f}")
        print(f"Nivel:      {colores[nivel]}{nivel}{self.RESET}")
        print(recomendacion)

    def preguntar_repetir(self):
        print()
        while True:
            respuesta = input("¿Desea evaluar otro estudiante? (s/n): ").strip().lower()
            if respuesta in ("s", "n"):
                return respuesta == "s"
            print("Responda s o n.")

    def mostrar_mensaje(self, mensaje):
        print(mensaje)
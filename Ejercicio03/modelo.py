class Estudiante:
    def __init__(self):
        self.nombre = ""
        self.nota1 = 0.0
        self.nota2 = 0.0
        self.nota3 = 0.0

    def calcular_promedio(self):
        return (self.nota1 + self.nota2 + self.nota3) / 3

    def clasificar(self):
        promedio = self.calcular_promedio()

        if promedio < 3.0:
            return "Bajo"
        elif promedio < 4.0:
            return "Basico"
        elif promedio < 4.6:
            return "Alto"
        else:
            return "Superior"

    def obtener_recomendacion(self):
        match self.clasificar():
            case "Bajo":
                return "Necesita reforzar sus aprendizajes."
            case "Basico":
                return "Cumple lo minimo, conviene reforzar algunos temas."
            case "Alto":
                return "Buen desempeño."
            case _:
                return "Desempeño excelente."
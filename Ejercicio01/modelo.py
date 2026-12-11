class Calculadora:
    def __init__(self):
        self.numero1 = 0.0
        self.numero2 = 0.0
        self.operacion = ""

    def es_division_por_cero(self):
        return self.operacion == "/" and self.numero2 == 0

    def calcular(self):
        match self.operacion:
            case "+":
                return self.numero1 + self.numero2
            case "-":
                return self.numero1 - self.numero2
            case "*":
                return self.numero1 * self.numero2
            case "/":
                return self.numero1 / self.numero2
            case _:
                return 0

    def verificar_respuesta(self, respuesta_usuario):
        return abs(respuesta_usuario - self.calcular()) < 0.01
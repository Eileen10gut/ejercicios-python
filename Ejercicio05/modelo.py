class Temperatura:
    CERO_ABSOLUTO_CELSIUS = -273.15

    def __init__(self):
        self.celsius = 0.0

    # F = C * 9/5 + 32
    def convertir_a_fahrenheit(self):
        return self.celsius * 9 / 5 + 32

    def es_valida(self):
        return self.celsius >= self.CERO_ABSOLUTO_CELSIUS
class CircuitoLed:
    def __init__(self):
        self.voltaje_fuente = 0.0
        self.voltaje_led = 0.0
        self.corriente_ma = 0.0

    # Conversion de mA a A
    def corriente_amperios(self):
        return self.corriente_ma / 1000

    # Datos coherentes: la fuente debe superar la caida del LED
    def datos_coherentes(self):
        return self.voltaje_fuente > self.voltaje_led

    # R = (Vf - VLED) / I
    def calcular_resistencia(self):
        return (self.voltaje_fuente - self.voltaje_led) / self.corriente_amperios()

    # Potencia en la resistencia: P = (Vf - VLED) * I
    def calcular_potencia(self):
        return (self.voltaje_fuente - self.voltaje_led) * self.corriente_amperios()
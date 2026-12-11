class SensorTemperatura:
    """Simula un sensor: la lectura la entrega el usuario, no hay hardware."""
    CERO_ABSOLUTO = -273.15

    def __init__(self):
        self._lectura = 0.0

    @property
    def lectura(self):
        return self._lectura

    @lectura.setter
    def lectura(self, valor):
        if valor < self.CERO_ABSOLUTO:
            raise ValueError("La temperatura no puede ser menor al cero absoluto.")
        self._lectura = valor

    @staticmethod
    def es_valida(valor):
        return valor >= SensorTemperatura.CERO_ABSOLUTO


class AlarmaTemperatura:
    LIMITE = 35.0

    def __init__(self, sensor):
        self.sensor = sensor
        self.activa = False

    # Evalua la lectura del sensor y actualiza el estado de la alarma
    def evaluar(self):
        self.activa = self.sensor.lectura > self.LIMITE
        return self.activa

    def exceso(self):
        return max(self.sensor.lectura - self.LIMITE, 0)
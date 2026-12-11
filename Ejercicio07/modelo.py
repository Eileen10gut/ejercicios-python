import time


class Temporizador:
    MAXIMO = 3600  # limite de 1 hora para evitar esperas enormes

    def __init__(self):
        self._segundos = 0

    # Propiedad con validacion (encapsulacion)
    @property
    def segundos(self):
        return self._segundos

    @segundos.setter
    def segundos(self, valor):
        if not self.es_valido(valor):
            raise ValueError("Los segundos deben ser un entero positivo.")
        self._segundos = valor

    @staticmethod
    def es_valido(valor):
        return 0 < valor <= Temporizador.MAXIMO

    # Espera un segundo (simula el paso del tiempo)
    def esperar_un_segundo(self):
        time.sleep(1)
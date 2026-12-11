class Iluminacion:
    MINIMO = 0
    MAXIMO = 100

    def __init__(self):
        self._nivel = 0.0

    # Propiedad con validacion (encapsulacion)
    @property
    def nivel(self):
        return self._nivel

    @nivel.setter
    def nivel(self, valor):
        if not self.es_valido(valor):
            raise ValueError("El nivel debe estar entre 0 y 100.")
        self._nivel = valor

    @staticmethod
    def es_valido(valor):
        return Iluminacion.MINIMO <= valor <= Iluminacion.MAXIMO

    def clasificar(self):
        if self._nivel < 30:
            return "Oscuridad"
        elif self._nivel <= 70:
            return "Luz moderada"
        else:
            return "Mucha luz"

    def obtener_recomendacion(self):
        if self._nivel < 30:
            return "Se recomienda encender las luces del salon."
        elif self._nivel <= 70:
            return "La iluminacion es adecuada."
        else:
            return "Se puede apagar alguna luz para ahorrar energia."
VOLTAJE = 1
CORRIENTE = 2
RESISTENCIA = 3

NOMBRES = {VOLTAJE: "Voltaje", CORRIENTE: "Corriente", RESISTENCIA: "Resistencia"}
UNIDAD_BASE = {VOLTAJE: "V", CORRIENTE: "A", RESISTENCIA: "ohm"}

# Unidades permitidas y su factor para pasar a la unidad base
FACTORES = {
    VOLTAJE: {"mV": 0.001, "V": 1, "kV": 1000},
    CORRIENTE: {"uA": 0.000001, "mA": 0.001, "A": 1},
    RESISTENCIA: {"ohm": 1, "kohm": 1000, "Mohm": 1000000},
}


class LeyOhm:
    def __init__(self):
        self._voltaje = 0.0
        self._corriente = 0.0
        self._resistencia = 0.0
        self.objetivo = VOLTAJE

    # Propiedades con validacion (encapsulacion)
    @property
    def voltaje(self):
        return self._voltaje

    @voltaje.setter
    def voltaje(self, valor):
        if valor <= 0:
            raise ValueError("El voltaje debe ser mayor que 0.")
        self._voltaje = valor

    @property
    def corriente(self):
        return self._corriente

    @corriente.setter
    def corriente(self, valor):
        if valor <= 0:
            raise ValueError("La corriente debe ser mayor que 0.")
        self._corriente = valor

    @property
    def resistencia(self):
        return self._resistencia

    @resistencia.setter
    def resistencia(self, valor):
        if valor <= 0:
            raise ValueError("La resistencia debe ser mayor que 0.")
        self._resistencia = valor

    # Formulas de la ley de Ohm
    def calcular(self):
        match self.objetivo:
            case 1:
                return self._corriente * self._resistencia   # V = I * R
            case 2:
                return self._voltaje / self._resistencia     # I = V / R
            case 3:
                return self._voltaje / self._corriente       # R = V / I
            case _:
                return 0

    # Margen de error del 1%
    def verificar_respuesta(self, respuesta_usuario):
        correcto = self.calcular()
        return abs(respuesta_usuario - correcto) <= abs(correcto) * 0.01

    @staticmethod
    def unidades_disponibles(magnitud):
        return ", ".join(FACTORES[magnitud].keys())

    # Devuelve el factor de la unidad, o None si no es valida
    @staticmethod
    def obtener_factor(magnitud, unidad):
        return FACTORES[magnitud].get(unidad)
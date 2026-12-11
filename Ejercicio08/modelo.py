import math


class PlanAhorro:
    def __init__(self):
        self.ahorro_diario = 0.0
        self.dias = 0
        self.meta = 0.0

    # Ciclo: suma el ahorro dia a dia
    def calcular_acumulado(self):
        acumulado = 0.0
        for _ in range(self.dias):
            acumulado += self.ahorro_diario
        return acumulado

    # Dia en que se alcanza la meta (None si no se alcanza en los dias indicados)
    def dia_meta_alcanzada(self):
        acumulado = 0.0
        for dia in range(1, self.dias + 1):
            acumulado += self.ahorro_diario
            if acumulado >= self.meta:
                return dia
        return None

    def alcanzo_meta(self):
        return self.calcular_acumulado() >= self.meta

    def dinero_faltante(self):
        return max(self.meta - self.calcular_acumulado(), 0)

    # Dias totales necesarios para llegar a la meta
    def dias_necesarios(self):
        return math.ceil(self.meta / self.ahorro_diario)
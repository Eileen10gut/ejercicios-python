from modelo import PlanAhorro
from vista import PlanAhorroVista
from controlador import PlanAhorroControlador

if __name__ == "__main__":
    modelo = PlanAhorro()
    vista = PlanAhorroVista()
    controlador = PlanAhorroControlador(modelo, vista)
    controlador.iniciar()
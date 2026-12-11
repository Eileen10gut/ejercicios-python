from modelo import CircuitoLed
from vista import CircuitoLedVista
from controlador import CircuitoLedControlador

if __name__ == "__main__":
    modelo = CircuitoLed()
    vista = CircuitoLedVista()
    controlador = CircuitoLedControlador(modelo, vista)
    controlador.iniciar()
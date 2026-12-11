from modelo import Calculadora
from vista import CalculadoraVista
from controlador import CalculadoraControlador

if __name__ == "__main__":
    modelo = Calculadora()
    vista = CalculadoraVista()
    controlador = CalculadoraControlador(modelo, vista)
    controlador.iniciar()
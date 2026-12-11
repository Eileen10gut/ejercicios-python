from modelo import Temporizador
from vista import TemporizadorVista
from controlador import TemporizadorControlador

if __name__ == "__main__":
    modelo = Temporizador()
    vista = TemporizadorVista()
    controlador = TemporizadorControlador(modelo, vista)
    controlador.iniciar()
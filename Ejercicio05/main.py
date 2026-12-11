from modelo import Temperatura
from vista import TemperaturaVista
from controlador import TemperaturaControlador

if __name__ == "__main__":
    modelo = Temperatura()
    vista = TemperaturaVista()
    controlador = TemperaturaControlador(modelo, vista)
    controlador.iniciar()
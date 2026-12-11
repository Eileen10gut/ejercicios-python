from modelo import Iluminacion
from vista import IluminacionVista
from controlador import IluminacionControlador

if __name__ == "__main__":
    modelo = Iluminacion()
    vista = IluminacionVista()
    controlador = IluminacionControlador(modelo, vista)
    controlador.iniciar()
from modelo import SensorTemperatura, AlarmaTemperatura
from vista import AlarmaVista
from controlador import AlarmaControlador

if __name__ == "__main__":
    sensor = SensorTemperatura()
    alarma = AlarmaTemperatura(sensor)
    vista = AlarmaVista()
    controlador = AlarmaControlador(alarma, vista)
    controlador.iniciar()
from modelo import LeyOhm
from vista import LeyOhmVista
from controlador import LeyOhmControlador

if __name__ == "__main__":
    modelo = LeyOhm()
    vista = LeyOhmVista()
    controlador = LeyOhmControlador(modelo, vista)
    controlador.iniciar()
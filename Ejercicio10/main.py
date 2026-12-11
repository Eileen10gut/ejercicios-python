from modelo import Inventario
from vista import InventarioVista
from controlador import InventarioControlador

if __name__ == "__main__":
    inventario = Inventario()
    vista = InventarioVista()
    controlador = InventarioControlador(inventario, vista)
    controlador.iniciar()
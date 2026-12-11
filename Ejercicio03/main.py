from modelo import Estudiante
from vista import EstudianteVista
from controlador import EstudianteControlador

if __name__ == "__main__":
    modelo = Estudiante()
    vista = EstudianteVista()
    controlador = EstudianteControlador(modelo, vista)
    controlador.iniciar()
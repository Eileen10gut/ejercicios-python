class EstudianteControlador:
    def __init__(self, modelo, vista):
        self.modelo = modelo
        self.vista = vista

    def iniciar(self):
        repetir = True
        while repetir:
            self.vista.limpiar_pantalla()
            self.vista.mostrar_titulo()

            self.modelo.nombre = self.vista.pedir_nombre()
            self.modelo.nota1 = self.vista.pedir_nota("Calificacion 1 (0 a 5): ")
            self.modelo.nota2 = self.vista.pedir_nota("Calificacion 2 (0 a 5): ")
            self.modelo.nota3 = self.vista.pedir_nota("Calificacion 3 (0 a 5): ")

            self.vista.mostrar_resultado(
                self.modelo.nombre,
                self.modelo.calcular_promedio(),
                self.modelo.clasificar(),
                self.modelo.obtener_recomendacion(),
            )

            repetir = self.vista.preguntar_repetir()

        self.vista.mostrar_mensaje("Gracias por usar el sistema.")
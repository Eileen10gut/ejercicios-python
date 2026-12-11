class IluminacionControlador:
    def __init__(self, modelo, vista):
        self.modelo = modelo
        self.vista = vista

    def iniciar(self):
        repetir = True
        while repetir:
            self.vista.limpiar_pantalla()
            self.vista.mostrar_titulo()

            self.modelo.nivel = self.vista.pedir_nivel()

            self.vista.mostrar_resultado(
                self.modelo.nivel,
                self.modelo.clasificar(),
                self.modelo.obtener_recomendacion(),
            )

            repetir = self.vista.preguntar_repetir()

        self.vista.mostrar_mensaje("Gracias por usar el clasificador.")
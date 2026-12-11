class TemperaturaControlador:
    def __init__(self, modelo, vista):
        self.modelo = modelo
        self.vista = vista

    def iniciar(self):
        repetir = True
        while repetir:
            self.vista.limpiar_pantalla()
            self.vista.mostrar_titulo()

            self.modelo.celsius = self.vista.pedir_celsius()

            if not self.modelo.es_valida():
                self.vista.mostrar_error_cero_absoluto()
            else:
                self.vista.mostrar_resultado(
                    self.modelo.celsius,
                    self.modelo.convertir_a_fahrenheit(),
                )

            repetir = self.vista.preguntar_repetir()

        self.vista.mostrar_mensaje("Gracias por usar el conversor.")
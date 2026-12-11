class CircuitoLedControlador:
    def __init__(self, modelo, vista):
        self.modelo = modelo
        self.vista = vista

    def iniciar(self):
        repetir = True
        while repetir:
            self.vista.limpiar_pantalla()
            self.vista.mostrar_titulo()

            self.modelo.voltaje_fuente = self.vista.pedir_valor("Voltaje de la fuente (V): ")
            self.modelo.voltaje_led = self.vista.pedir_valor("Caida de voltaje del LED (V): ")
            self.modelo.corriente_ma = self.vista.pedir_valor("Corriente deseada (mA): ")

            if not self.modelo.datos_coherentes():
                self.vista.mostrar_incoherencia()
            else:
                self.vista.mostrar_resultado(
                    self.modelo.calcular_resistencia(),
                    self.modelo.calcular_potencia(),
                )

            repetir = self.vista.preguntar_repetir()

        self.vista.mostrar_mensaje("Gracias por usar la calculadora.")
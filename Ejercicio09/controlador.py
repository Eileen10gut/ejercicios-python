class AlarmaControlador:
    def __init__(self, alarma, vista):
        self.alarma = alarma
        self.vista = vista

    def iniciar(self):
        repetir = True
        while repetir:
            self.vista.limpiar_pantalla()
            self.vista.mostrar_titulo()

            self.alarma.sensor.lectura = self.vista.pedir_temperatura()

            if self.alarma.evaluar():
                self.vista.mostrar_alarma(self.alarma.sensor.lectura, self.alarma.exceso())
            else:
                self.vista.mostrar_normal(self.alarma.sensor.lectura)

            repetir = self.vista.preguntar_repetir()

        self.vista.mostrar_mensaje("Simulacion finalizada.")
from modelo import VOLTAJE, CORRIENTE, RESISTENCIA, UNIDAD_BASE


class LeyOhmControlador:
    def __init__(self, modelo, vista):
        self.modelo = modelo
        self.vista = vista

    def iniciar(self):
        repetir = True
        while repetir:
            self.vista.limpiar_pantalla()
            self.vista.mostrar_titulo()

            objetivo = self.vista.pedir_magnitud()
            self.modelo.objetivo = objetivo

            # Solo se piden las dos magnitudes conocidas
            if objetivo != VOLTAJE:
                self.modelo.voltaje = self.vista.pedir_medida(VOLTAJE, "Voltaje conocido")
            if objetivo != CORRIENTE:
                self.modelo.corriente = self.vista.pedir_medida(CORRIENTE, "Corriente conocida")
            if objetivo != RESISTENCIA:
                self.modelo.resistencia = self.vista.pedir_medida(RESISTENCIA, "Resistencia conocida")

            respuesta = self.vista.pedir_medida(objetivo, "¿Cual cree que es el resultado?")

            correcto = self.modelo.calcular()
            unidad = UNIDAD_BASE[objetivo]

            if self.modelo.verificar_respuesta(respuesta):
                self.vista.mostrar_acierto(correcto, unidad)
            else:
                self.vista.mostrar_error(correcto, unidad)

            repetir = self.vista.preguntar_repetir()

        self.vista.mostrar_mensaje("Gracias por usar la calculadora.")
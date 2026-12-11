class CalculadoraControlador:
    def __init__(self, modelo, vista):
        self.modelo = modelo
        self.vista = vista

    def iniciar(self):
        repetir = True
        while repetir:
            self.vista.limpiar_pantalla()
            self.vista.mostrar_titulo()

            self.modelo.numero1 = self.vista.pedir_numero("Primer numero: ")
            self.modelo.numero2 = self.vista.pedir_numero("Segundo numero: ")
            self.modelo.operacion = self.vista.pedir_operacion()

            if self.modelo.es_division_por_cero():
                self.vista.mostrar_mensaje("Error: no se puede dividir entre cero.")
            else:
                respuesta = self.vista.pedir_respuesta()
                if self.modelo.verificar_respuesta(respuesta):
                    self.vista.mostrar_acierto()
                else:
                    self.vista.mostrar_error(self.modelo.calcular())

            repetir = self.vista.preguntar_repetir()

        self.vista.mostrar_mensaje("Gracias por usar la calculadora.")
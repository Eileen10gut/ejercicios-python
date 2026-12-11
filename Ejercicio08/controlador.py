class PlanAhorroControlador:
    def __init__(self, modelo, vista):
        self.modelo = modelo
        self.vista = vista

    def iniciar(self):
        repetir = True
        while repetir:
            self.vista.limpiar_pantalla()
            self.vista.mostrar_titulo()

            self.modelo.ahorro_diario = self.vista.pedir_dinero("Cantidad que ahorra por dia ($): ")
            self.modelo.dias = self.vista.pedir_dias("Numero de dias: ")
            self.modelo.meta = self.vista.pedir_dinero("Valor de la meta ($): ")

            self.vista.mostrar_resultado(
                self.modelo.calcular_acumulado(),
                self.modelo.meta,
                self.modelo.alcanzo_meta(),
                self.modelo.dinero_faltante(),
                self.modelo.dia_meta_alcanzada(),
                self.modelo.dias_necesarios(),
            )

            repetir = self.vista.preguntar_repetir()

        self.vista.mostrar_mensaje("Gracias por usar el planificador.")
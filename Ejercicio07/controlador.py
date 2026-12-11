class TemporizadorControlador:
    def __init__(self, modelo, vista):
        self.modelo = modelo
        self.vista = vista

    def iniciar(self):
        repetir = True
        while repetir:
            self.vista.limpiar_pantalla()
            self.vista.mostrar_titulo()

            self.modelo.segundos = self.vista.pedir_segundos()
            print()

            # Ciclo for descendente hasta llegar a cero
            for i in range(self.modelo.segundos, -1, -1):
                self.vista.mostrar_numero(i)
                if i > 0:
                    self.modelo.esperar_un_segundo()

            self.vista.mostrar_final()

            repetir = self.vista.preguntar_repetir()

        self.vista.mostrar_mensaje("Gracias por usar el temporizador.")
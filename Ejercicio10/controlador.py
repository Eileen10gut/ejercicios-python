from modelo import Componente


class InventarioControlador:
    def __init__(self, inventario, vista):
        self.inventario = inventario
        self.vista = vista
        self.vista.set_controlador(self)

    def iniciar(self):
        self._refrescar()
        self.vista.iniciar()

    def registrar(self):
        nombre, texto_cantidad, texto_precio = self.vista.leer_formulario()

        try:
            cantidad = int(texto_cantidad.strip())
        except ValueError:
            self.vista.mostrar_error("La cantidad debe ser un numero entero.")
            return

        try:
            precio = float(texto_precio.strip().replace(",", "."))
        except ValueError:
            self.vista.mostrar_error("El precio debe ser un numero.")
            return

        try:
            componente = Componente(nombre, cantidad, precio)
        except ValueError as error:
            self.vista.mostrar_error(str(error))
            return

        self.inventario.agregar(componente)
        self.vista.limpiar_formulario()
        self._refrescar()

        if componente.necesita_reposicion():
            self.vista.mostrar_alerta(componente)

    def _refrescar(self):
        self.vista.mostrar_tabla(self.inventario.componentes)
        self.vista.mostrar_total(self.inventario.valor_total())
        self.vista.mostrar_resumen_alertas(self.inventario.cantidad_en_alerta())
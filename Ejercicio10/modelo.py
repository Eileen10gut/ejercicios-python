class Componente:
    STOCK_MINIMO = 5

    def __init__(self, nombre, cantidad, precio):
        self.nombre = nombre
        self.cantidad = cantidad
        self.precio = precio

    # Propiedades con validacion (encapsulacion)
    @property
    def nombre(self):
        return self._nombre

    @nombre.setter
    def nombre(self, valor):
        if not valor or not valor.strip():
            raise ValueError("El nombre no puede estar vacio.")
        self._nombre = valor.strip()

    @property
    def cantidad(self):
        return self._cantidad

    @cantidad.setter
    def cantidad(self, valor):
        if valor < 0:
            raise ValueError("La cantidad no puede ser negativa.")
        self._cantidad = valor

    @property
    def precio(self):
        return self._precio

    @precio.setter
    def precio(self, valor):
        if valor <= 0:
            raise ValueError("El precio debe ser mayor que 0.")
        self._precio = valor

    def valor_total(self):
        return self._cantidad * self._precio

    def necesita_reposicion(self):
        return self._cantidad < self.STOCK_MINIMO


class Inventario:
    def __init__(self):
        self._componentes = []

    def agregar(self, componente):
        self._componentes.append(componente)

    @property
    def componentes(self):
        return list(self._componentes)

    def valor_total(self):
        total = 0.0
        for componente in self._componentes:
            total += componente.valor_total()
        return total

    def cantidad_en_alerta(self):
        return sum(1 for c in self._componentes if c.necesita_reposicion())
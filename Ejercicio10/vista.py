import tkinter as tk
from tkinter import ttk, messagebox


class InventarioVista:
    def __init__(self):
        self.controlador = None

        self.root = tk.Tk()
        self.root.title("Inventario de componentes electronicos")
        self.root.geometry("780x540")
        self.root.minsize(700, 480)

        self.var_nombre = tk.StringVar()
        self.var_cantidad = tk.StringVar()
        self.var_precio = tk.StringVar()

        self._crear_formulario()
        self._crear_tabla()
        self._crear_resumen()

    def set_controlador(self, controlador):
        self.controlador = controlador

    # ---------- construccion de la ventana ----------
    def _crear_formulario(self):
        marco = ttk.LabelFrame(self.root, text="Registrar componente", padding=12)
        marco.pack(fill="x", padx=12, pady=(12, 6))

        ttk.Label(marco, text="Nombre:").grid(row=0, column=0, sticky="w", padx=4, pady=4)
        self.entrada_nombre = ttk.Entry(marco, textvariable=self.var_nombre, width=30)
        self.entrada_nombre.grid(row=0, column=1, padx=4, pady=4)

        ttk.Label(marco, text="Cantidad:").grid(row=0, column=2, sticky="w", padx=4, pady=4)
        ttk.Entry(marco, textvariable=self.var_cantidad, width=12).grid(row=0, column=3, padx=4, pady=4)

        ttk.Label(marco, text="Precio unitario ($):").grid(row=1, column=0, sticky="w", padx=4, pady=4)
        ttk.Entry(marco, textvariable=self.var_precio, width=30).grid(row=1, column=1, padx=4, pady=4)

        boton = ttk.Button(marco, text="Registrar", command=self._al_registrar)
        boton.grid(row=1, column=3, padx=4, pady=4)

        self.lbl_error = tk.Label(marco, text="", fg="#b00000")
        self.lbl_error.grid(row=2, column=0, columnspan=4, sticky="w", padx=4)

        self.root.bind("<Return>", lambda evento: self._al_registrar())

    def _crear_tabla(self):
        marco = ttk.LabelFrame(self.root, text="Inventario registrado", padding=8)
        marco.pack(fill="both", expand=True, padx=12, pady=6)

        columnas = ("nombre", "cantidad", "precio", "total", "estado")
        self.tabla = ttk.Treeview(marco, columns=columnas, show="headings", height=8)
        encabezados = {
            "nombre": "Componente",
            "cantidad": "Cantidad",
            "precio": "Precio unitario",
            "total": "Valor total",
            "estado": "Estado",
        }
        anchos = {"nombre": 220, "cantidad": 80, "precio": 120, "total": 130, "estado": 150}
        for col in columnas:
            self.tabla.heading(col, text=encabezados[col])
            self.tabla.column(col, width=anchos[col], anchor="center")

        self.tabla.tag_configure("bajo", background="#ffd6d6", foreground="#b00000")
        self.tabla.tag_configure("normal", background="#e6f6e6", foreground="#1a5e1a")

        barra = ttk.Scrollbar(marco, orient="vertical", command=self.tabla.yview)
        self.tabla.configure(yscrollcommand=barra.set)
        self.tabla.pack(side="left", fill="both", expand=True)
        barra.pack(side="right", fill="y")

    def _crear_resumen(self):
        marco = ttk.Frame(self.root, padding=(12, 6, 12, 12))
        marco.pack(fill="x")

        self.lbl_total = tk.Label(marco, text="Valor total del inventario: $0.00",
                                  font=("Segoe UI", 12, "bold"))
        self.lbl_total.pack(anchor="w")

        self.lbl_alerta = tk.Label(marco, text="", font=("Segoe UI", 10, "bold"), fg="#b00000")
        self.lbl_alerta.pack(anchor="w", pady=(4, 0))

    # ---------- eventos ----------
    def _al_registrar(self):
        if self.controlador is not None:
            self.controlador.registrar()

    # ---------- metodos que usa el controlador ----------
    def leer_formulario(self):
        return self.var_nombre.get(), self.var_cantidad.get(), self.var_precio.get()

    def limpiar_formulario(self):
        self.var_nombre.set("")
        self.var_cantidad.set("")
        self.var_precio.set("")
        self.lbl_error.config(text="")
        self.entrada_nombre.focus_set()

    def mostrar_error(self, mensaje):
        self.lbl_error.config(text=mensaje)

    def mostrar_tabla(self, componentes):
        for fila in self.tabla.get_children():
            self.tabla.delete(fila)
        for c in componentes:
            if c.necesita_reposicion():
                estado, etiqueta = "Solicitar material", "bajo"
            else:
                estado, etiqueta = "Stock suficiente", "normal"
            self.tabla.insert(
                "", "end",
                values=(c.nombre, c.cantidad, f"${c.precio:,.2f}", f"${c.valor_total():,.2f}", estado),
                tags=(etiqueta,),
            )

    def mostrar_total(self, total):
        self.lbl_total.config(text=f"Valor total del inventario: ${total:,.2f}")

    def mostrar_resumen_alertas(self, cantidad):
        if cantidad > 0:
            self.lbl_alerta.config(text=f"ALERTA: {cantidad} componente(s) con menos de 5 unidades.")
        else:
            self.lbl_alerta.config(text="")

    def mostrar_alerta(self, componente):
        messagebox.showwarning(
            "Alerta de inventario",
            f"El componente '{componente.nombre}' tiene solo {componente.cantidad} unidad(es).\n"
            "Es necesario solicitar nuevos materiales.",
        )

    def iniciar(self):
        self.entrada_nombre.focus_set()
        self.root.mainloop()
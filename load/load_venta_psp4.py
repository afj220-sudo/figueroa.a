from PyQt5 import QtWidgets, QtCore, uic
from ejercicio4.psp4 import regresionLineal


class VentanaPSP4(QtWidgets.QDialog):
    """
    Ventana Qt para PSP 4 — Regresión Lineal, Correlación y
    Predicción con Intervalo al 70 %.

    Usa regresionLineal (psp4.py), que a su vez llama a
    busquedaInversaT (psp3.py), que hereda de integracionSimpson (psp2/3).
    """

    # etiquetas para la tabla de resultados (orden = filas)
    _PARAMETROS = [
        ("r\u2093\u2099", "r_xy"),
        ("r\u00b2",       "r2"),
        ("tail area",     "tail_area"),
        ("\u03b2\u2080",  "beta0"),
        ("\u03b2\u2081",  "beta1"),
        ("y\u2096",       "yk"),
        ("Range",         "rango"),
        ("UPI (70%)",     "UPI_70"),
        ("LPI (70%)",     "LPI_70"),
    ]

    def __init__(self):
        super().__init__()
        uic.loadUi("gui/ventana_psp_4.ui", self)

        # señales
        self.btnCalcular.clicked.connect(self._calcular)
        self.btnCaso1.clicked.connect(self._cargar_caso1)
        self.btnSalir.clicked.connect(self.close)

        # configurar tabla
        self._inicializar_tabla()

    # ── tabla ────────────────────────────────────────────────────────────────
    def _inicializar_tabla(self):
        tabla = self.tablaResultados
        tabla.setRowCount(len(self._PARAMETROS))
        tabla.setColumnCount(2)
        tabla.setHorizontalHeaderLabels(["Parámetro", "Valor"])
        tabla.horizontalHeader().setSectionResizeMode(
            0, QtWidgets.QHeaderView.ResizeToContents)
        tabla.horizontalHeader().setSectionResizeMode(
            1, QtWidgets.QHeaderView.Stretch)
        tabla.verticalHeader().setVisible(False)

        for fila, (nombre, _) in enumerate(self._PARAMETROS):
            item_nombre = QtWidgets.QTableWidgetItem(nombre)
            item_nombre.setTextAlignment(
                QtCore.Qt.AlignRight | QtCore.Qt.AlignVCenter)
            item_nombre.setForeground(
                QtWidgets.QApplication.palette().mid())
            tabla.setItem(fila, 0, item_nombre)
            tabla.setItem(fila, 1, QtWidgets.QTableWidgetItem("—"))

    def _actualizar_tabla(self, modelo: regresionLineal):
        fmt = {
            "r_xy":      lambda v: f"{v:.9f}",
            "r2":        lambda v: f"{v:.8f}",
            "tail_area": lambda v: f"{v:.8e}",
            "beta0":     lambda v: f"{v:.8f}",
            "beta1":     lambda v: f"{v:.9f}",
            "yk":        lambda v: f"{v:.7f}",
            "rango":     lambda v: f"{v:.7f}",
            "UPI_70":    lambda v: f"{v:.7f}",
            "LPI_70":    lambda v: f"{v:.6f}",
        }
        for fila, (_, attr) in enumerate(self._PARAMETROS):
            valor = getattr(modelo, attr)
            texto = fmt[attr](valor)
            item  = QtWidgets.QTableWidgetItem(texto)
            item.setTextAlignment(
                QtCore.Qt.AlignRight | QtCore.Qt.AlignVCenter)
            self.tablaResultados.setItem(fila, 1, item)

    # ── lógica de cálculo ────────────────────────────────────────────────────
    def _calcular(self):
        try:
            x_vals = [float(v.strip())
                      for v in self.editX.toPlainText().split(",")
                      if v.strip()]
            y_vals = [float(v.strip())
                      for v in self.editY.toPlainText().split(",")
                      if v.strip()]
            xk     = float(self.editXk.text().strip())

            if len(x_vals) != len(y_vals):
                raise ValueError("x e y deben tener el mismo número de valores.")
            if len(x_vals) < 3:
                raise ValueError("Se necesitan al menos 3 pares de datos.")

            modelo = regresionLineal(x_vals, y_vals, xk)
            modelo.calcularOperaciones()
            self._actualizar_tabla(modelo)

        except ValueError as e:
            QtWidgets.QMessageBox.warning(
                self, "Error de entrada",
                f"Verifica los datos ingresados.\n{e}")
        except Exception as e:
            QtWidgets.QMessageBox.critical(
                self, "Error",
                f"Ocurrió un error inesperado:\n{e}")

    # ── caso de prueba (Test 1 del PDF) ──────────────────────────────────────
    def _cargar_caso1(self):
        """
        Test 1 del PDF — PSP 4.
        Valores esperados:
            r_xy  = 0.954496574    r²  = 0.91106371
            tail  = 1.77517E-05    β₀  = -22.55253275
            β₁    = 1.727932426    yₖ  = 644.4293838
            Range = 230.0017197    UPI = 874.4311035   LPI = 414.427664
        """
        x = "160, 591, 114, 229, 331, 116, 398, 196, 112, 45, 80, 47, " \
            "472, 260, 330"
        y = "252, 1000, 191, 394, 545, 138, 718, 271, 274, 89, 139, 52, " \
            "605, 352, 468"
        self.editX.setPlainText(x)
        self.editY.setPlainText(y)
        self.editXk.setText("386")

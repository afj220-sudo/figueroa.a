from PyQt5 import QtWidgets, QtCore, uic
from ejercicio4.psp4 import regresionLineal


class VentanaPSP4(QtWidgets.QDialog):

    _PARAMETROS = [
        ("r\u2093\u2099",  "r_xy"),
        ("r\u00b2",         "r2"),
        ("tail area",       "tail_area"),
        ("\u03b2\u2080",    "beta0"),
        ("\u03b2\u2081",    "beta1"),
        ("y\u2096",         "yk"),
        ("Range",           "rango"),
        ("UPI (70%)",       "UPI_70"),
        ("LPI (70%)",       "LPI_70"),
    ]

    def __init__(self):
        super().__init__()
        uic.loadUi("gui/ventana_psp_4.ui", self)
        self.btnCalcular.clicked.connect(self._calcular)
        self.btnCaso1.clicked.connect(self._cargar_caso1)
        self.btnSalir.clicked.connect(self.close)
        self._inicializar_tabla()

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
            item = QtWidgets.QTableWidgetItem(nombre)
            item.setTextAlignment(QtCore.Qt.AlignRight | QtCore.Qt.AlignVCenter)
            item.setForeground(QtWidgets.QApplication.palette().mid())
            tabla.setItem(fila, 0, item)
            tabla.setItem(fila, 1, QtWidgets.QTableWidgetItem("—"))

    def _actualizar_tabla(self, m):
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
            texto = fmt[attr](getattr(m, attr))
            item  = QtWidgets.QTableWidgetItem(texto)
            item.setTextAlignment(QtCore.Qt.AlignRight | QtCore.Qt.AlignVCenter)
            self.tablaResultados.setItem(fila, 1, item)

    def _calcular(self):
        try:
            x_vals = [float(v.strip()) for v in self.editX.toPlainText().split(",") if v.strip()]
            y_vals = [float(v.strip()) for v in self.editY.toPlainText().split(",") if v.strip()]
            xk     = float(self.editXk.text().strip())
            if len(x_vals) != len(y_vals):
                raise ValueError("x e y deben tener el mismo número de valores.")
            if len(x_vals) < 3:
                raise ValueError("Se necesitan al menos 3 pares de datos.")
            modelo = regresionLineal(x_vals, y_vals, xk)
            modelo.calcularOperaciones()
            self._actualizar_tabla(modelo)
        except ValueError as e:
            QtWidgets.QMessageBox.warning(self, "Error de entrada", str(e))
        except Exception as e:
            QtWidgets.QMessageBox.critical(self, "Error", str(e))

    def _cargar_caso1(self):
      
        self.editX.setPlainText("130, 650, 99, 150, 128, 302, 95, 945, 368, 961")
        self.editY.setPlainText("186, 699, 132, 272, 291, 331, 199, 1890, 788, 1601")
        self.editXk.setText("386")

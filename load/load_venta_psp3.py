from PyQt5 import QtWidgets, uic
from ejercicio3.psp3 import busquedaInversaT


class VentanaPSP3(QtWidgets.QDialog):
    def __init__(self):
        super().__init__()
        uic.loadUi("gui/ventana_psp_3.ui", self)
        self.btnCalcular.clicked.connect(self.btnCalcularClick)
        self.btnCaso1.clicked.connect(self.btnCaso1Click)
        self.btnCaso2.clicked.connect(self.btnCaso2Click)
        self.btnCaso3.clicked.connect(self.btnCaso3Click)
        self.btnSalir.clicked.connect(self.close)

    def btnCalcularClick(self):
        try:
            val_p   = float(self.editP.text())
            val_dof = float(self.editDof.text())
            cal = busquedaInversaT(val_p, val_dof)
            cal.calcularOperaciones()
            self.labelXResultado.setText(f"{cal.x:.5f}")
        except Exception:
            QtWidgets.QMessageBox.warning(self, "Error",
                "Verifica que los valores de p y grados de libertad sean válidos.")

    # ── casos de prueba del PDF ──────────────────────────────────────────
    def btnCaso1Click(self):   # p=0.20, dof=6  → x≈0.55338
        self.editP.setText("0.20")
        self.editDof.setText("6")

    def btnCaso2Click(self):   # p=0.45, dof=15 → x≈1.75305
        self.editP.setText("0.45")
        self.editDof.setText("15")

    def btnCaso3Click(self):   # p=0.495, dof=4 → x≈4.60409
        self.editP.setText("0.495")
        self.editDof.setText("4")

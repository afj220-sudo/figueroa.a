import os
from PyQt5 import QtWidgets, uic, QtCore
from load.load_venta_psp1 import VentanaPSP1
from load.load_venta_psp2 import VentanaPSP2
from load.load_venta_psp3 import VentanaPSP3
from load.load_venta_psp4 import VentanaPSP4


class VentanaMenu(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi("gui/ventana_menu.ui", self)
        self.showMaximized()
        self.ActionPSP1.triggered.connect(self.abrir_psp1)
        self.ActionPSP2.triggered.connect(self.abrir_psp2)
        self.ActionPSP3.triggered.connect(self.abrir_psp3)
        self.ActionPSP4.triggered.connect(self.abrir_psp4)

    def abrir_psp1(self):
        VentanaPSP1().exec()

    def abrir_psp2(self):
        VentanaPSP2().exec()

    def abrir_psp3(self):
        VentanaPSP3().exec()

    def abrir_psp4(self):
        VentanaPSP4().exec()

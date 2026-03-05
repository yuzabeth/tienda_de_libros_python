from vista.vista import VentanaPrincipal
from controlador.ctrl_Principal import controladorPrincipal
from PyQt6 import QtWidgets
import sys

if __name__=="__main__":
    app = QtWidgets.QApplication(sys.argv)
    controlador = controladorPrincipal(VentanaPrincipal())
    controlador.Iniciar()
    app.exec()
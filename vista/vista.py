from PyQt6 import QtWidgets
from vista.Bodega import Ui_bodega
from vista.Clientes import Ui_clientes
from vista.proveedor import Ui_proveedor
from vista.Factura import Ui_factura
from vista.Transacciones import Ui_transacciones
from vista.Libros import Ui_libro
from vista.VentanaPrincipal import Ui_MainWindow

class VentanaPrincipal(QtWidgets.QMainWindow, Ui_MainWindow):
    def __init__(self, parent=None):
        super(VentanaPrincipal,self).__init__(parent)
        self.setupUi(self)

class Abastecer(QtWidgets.QMainWindow,Ui_bodega):
    def __init__(self,parent=None):
        super(Abastecer, self).__init__(parent)
        self.setupUi(self)

class Facturacion(QtWidgets.QMainWindow,Ui_factura):
    def __init__(self,parent=None):
        super(Facturacion, self).__init__(parent)
        self.setupUi(self)

class ConsultarTransacciones(QtWidgets.QMainWindow,Ui_transacciones):
    def __init__(self,parent=None):
        super(ConsultarTransacciones, self).__init__(parent)
        self.setupUi(self)

class AdministrarClientes(QtWidgets.QMainWindow,Ui_clientes):
    def __init__(self,parent=None):
        super(AdministrarClientes, self).__init__(parent)
        self.setupUi(self)

class AdministrarProveedores(QtWidgets.QMainWindow,Ui_proveedor):
    def __init__(self,parent=None):
        super(AdministrarProveedores, self).__init__(parent)
        self.setupUi(self)

class AdministrarLibros(QtWidgets.QMainWindow,Ui_libro):
    def __init__(self,parent=None):
        super(AdministrarLibros, self).__init__(parent)
        self.setupUi(self)

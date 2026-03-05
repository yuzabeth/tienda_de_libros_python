import sys
from vista.vista import VentanaPrincipal,Abastecer,Facturacion,ConsultarTransacciones,AdministrarLibros,AdministrarProveedores,AdministrarClientes
from controlador.ctrl_Bodega import controladorBodega
from controlador.ctrl_Cliente import controladorCliente
from controlador.ctrl_Proveedor import controladorProveedor
from controlador.ctrl_Factura import controladorFactura
from controlador.ctrl_Libro import controladorLibro
from controlador.ctrl_Transacciones import controladorTransaccion
class controladorPrincipal():
    #def __int__(self,vista,principal):
    def __init__(self,vista):
        self.vista = vista
        #se conecta todas las interfaces
        self.vista.actionClientes.triggered.connect(self.AdminClientes)
        self.vista.actionProveedores.triggered.connect(self.AdminProveedores)
        self.vista.actionLibros.triggered.connect(self.AdminLibros)
        self.vista.actionTransacciones.triggered.connect(self.AdminTransacciones)
        self.vista.pushButton_2.clicked.connect(self.AdminFacturas)
        self.vista.pushButton.clicked.connect(self.AdminBodega)

    def Iniciar(self):
        self.vista.show()

    def AdminClientes(self):
        self.admin=controladorCliente(AdministrarClientes())
        self.admin.Iniciar()

    def AdminProveedores(self):
        self.prov=controladorProveedor(AdministrarProveedores())
        self.prov.Iniciar()

    def AdminLibros(self):
        self.libro=controladorLibro(AdministrarLibros())
        self.libro.Iniciar()

    def AdminTransacciones(self):
        self.trans=controladorTransaccion(ConsultarTransacciones())
        self.trans.Iniciar()

    def AdminBodega(self):
        self.abastecer=controladorBodega(Abastecer())
        self.abastecer.Iniciar()

    def AdminFacturas(self):
        self.vender=controladorFactura(Facturacion())
        self.vender.Iniciar()

    def Salir(self):
        sys.exit(0)
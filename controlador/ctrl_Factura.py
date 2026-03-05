
from PyQt6 import QtWidgets
from PyQt6.QtWidgets import QMessageBox
from modelo.Archivos import Archivos
from modelo.modTransacciones import Transacciones
from modelo.Validaciones import Validar
from modelo.modFactura import Factura
from datetime import datetime
from modelo.modLibro import Libro
from modelo.modVentasNoRealizadas import ventasNoRealizadas

class controladorFactura():
    def __init__(self,vista):
        self.vista=vista
        self.ListaFacturas=[]
        #se conecta a los botones las interfaces
        self.vista.btnBuscarFactura.clicked.connect(self.BuscarCliente)
        self.vista.btnAgregarFactura.clicked.connect(self.AgregarALaFactura)
        self.vista.btnGenerar.clicked.connect(self.GenerarFactura)
        self.vista.btnSalirFactura.clicked.connect(self.SalirFactura)

    def Iniciar(self):
        self.vista.show()

    def SalirFactura(self):
        self.vista.close()

    def BuscarCliente(self):
        archivo=Archivos()
        cedula=self.vista.txtCedulaFactura.text()
        if cedula=="":
            QMessageBox.warning(self.vista, "ERROR","Campo de busqueda vacío!")
        else:
            if archivo.ExisteArchivo("Clientes.dat")==True:#valida que el archivo exista
                lista=archivo.LeerArchivo("Clientes.dat")#leer el archivo
                listaDatos=archivo.BuscarArchivo("Clientes.dat", cedula) #Busca el archivo
                if listaDatos!=False:
                    self.vista.txtNombreFactura.setText(listaDatos[1])
                    self.vista.txtApellidoFactura.setText(listaDatos[2])
                    self.vista.txtDireccionFactura.setText(listaDatos[3])
                    self.vista.txtTelefonoFactura.setText(listaDatos[4])
                    self.vista.txtCorreoFactura.setText(listaDatos[5])
                else:QMessageBox.warning(self.vista, "ERROR","Cliente No existe, debe Aregarlo Primero")
            else:QMessageBox.warning(self.vista, "ERROR","No existen clientes Agregados!")

    def AgregarALaFactura(self):
        archivo=Archivos()
        valida=Validar()
        listaTransaccion=list()
        cedula=self.vista.txtCedulaFactura.text()
        isbn=self.vista.txtIsbnFactura.text()
        cantidad=self.vista.txtCantidadFactura.text()
        datos=[cedula,isbn,cantidad]
        if valida.TextoLlenos(datos)==True:#se valida que todos los campos esten llenos
            if archivo.ExisteArchivo("Libros.dat")==True:#valida que el archivo exista
                lista=archivo.BuscarISBN("Libros.dat",isbn)
                if lista!=False:
                    if archivo.VerificaCantidad("Libros.dat",isbn,int(cantidad))==True:
                        listaLibros=archivo.BuscarISBN("Libros.dat",isbn)
                        if int(cantidad)<=int(listaLibros[4]):
                            precio=self.CalculoPrecio(isbn,int(cantidad))
                            crear=ventasNoRealizadas(cedula,isbn,cantidad,precio)
                            libro=archivo.BuscarISBN("Libros.dat",isbn) #busca el isbn del libro en el archivo
                            titulo=libro[1]
                            precioCompra=libro[2]
                            precioVenta=libro[3]
                            ejemplares=libro[4]
                            cantidad=str(int(ejemplares)-int(cantidad))
                            self.CambiarDatos(isbn,titulo,precioCompra,precioVenta,cantidad)
                            self.ListaFacturas.append(crear)
                            if archivo.ExisteArchivo("Transacciones.dat")==True: #valida que el archivo exista
                                listaTransaccion=archivo.LeerArchivo("Transacciones.dat")
                                fecha=datetime.now()
                                anio=str(fecha.year)
                                mes=str(fecha.month)
                                dia=str(fecha.day)
                                trans=Transacciones(anio,mes,dia,isbn,"venta")
                                listaTransaccion.append(trans)
                                archivo.EscribirArchivo("Transacciones.dat", listaTransaccion) #escribe en el archivo la informacion
                            else:
                                fecha=datetime.now()
                                anio=str(fecha.year)
                                mes=str(fecha.month)
                                dia=str(fecha.day)

                                trans=Transacciones(anio,mes,dia,isbn,"venta")
                                listaTransaccion.append(trans)#Agreda los datos a la lista
                                archivo.EscribirArchivo("Transacciones.dat", listaTransaccion) #escribe en el archivo la informacion
                        else:
                            QMessageBox.warning(self.vista,"Venta","No existe esa cantidad")
                        self.cargarTabla(isbn)
                        self.CalculSubtotal()
                    else:QMessageBox.warning(self.vista, "ERROR","No existe esa cantidad de libros!")
                else:QMessageBox.warning(self.vista, "ERROR","No existe el ISBN del libro!")
            else:QMessageBox.warning(self.vista, "ERROR","No existen libros agregados!")
        else:QMessageBox.warning(self.vista, "ERROR","Campos Vacíos!")

    def cargarTabla(self,isbn):
        validar=Validar()
        archivo=Archivos()
        lista=archivo.BuscarISBN("Libros.dat",isbn)
        self.vista.tabFactura.setRowCount(len(self.ListaFacturas))
        row=0
        for j in self.ListaFacturas:
            self.vista.tabFactura.setItem(row,0,QtWidgets.QTableWidgetItem(j.isbn))
            self.vista.tabFactura.setItem(row,1,QtWidgets.QTableWidgetItem(lista[1]))
            self.vista.tabFactura.setItem(row,2,QtWidgets.QTableWidgetItem(j.cantidad))
            self.vista.tabFactura.setItem(row,3,QtWidgets.QTableWidgetItem(j.precio))
            row=row+1
            print(lista[1])

    def CalculoPrecio(self,isbn,cantidadMultiplicar):
        archivo=Archivos()
        precio=float(archivo.ObtenerPrecio("Libros.dat", isbn))
        total=float(cantidadMultiplicar*precio)
        return str(total)

    def CalculSubtotal(self):
        suma=0
        for i in self.ListaFacturas:
            suma=suma+float(i.precio)
        self.vista.txtSubTotalFactura.setText(str(suma))
        iva=0.12*float(suma)
        total=iva+float(suma)
        self.vista.txtTotalFactura.setText(str(total))

    def GenerarFactura(self):
        archivo=Archivos()
        cedula=self.vista.txtCedulaFactura.text()
        total=self.vista.txtTotalFactura.text()
        lista=[]
        if archivo.ExisteArchivo("Facturas.dat")==True: #valida que el archivo exista
            lista=archivo.LeerArchivo("Facturas.dat")
            crear=Factura(cedula,total)
            lista.append(crear)
            archivo.EscribirArchivo("Facturas.dat", lista) #escribe en el archivo la informacion
            QMessageBox.information(self.vista,"Venta","Venta Realizada")
        else:
            crear=Factura(cedula,total)
            lista.append(crear)
            archivo.EscribirArchivo("Facturas.dat", lista)
            QMessageBox.information(self.vista,"Venta","Venta Realizada") #escribe en el archivo la informacion


    def CambiarDatos(self,isbn,titulo,precioCompra,precioVenta,cantidad):#actualiza el archivo
        archivo=Archivos()
        indice=archivo.BuscarIndiceISBN("Libros.dat",isbn)
        lista=archivo.LeerArchivo("Libros.dat")
        lista.pop(indice)
        crear=Libro(isbn,titulo,precioCompra,precioVenta,cantidad)
        lista.append(crear)
        archivo.EscribirArchivo("Libros.dat", lista) #escribe en el archivo la informacion

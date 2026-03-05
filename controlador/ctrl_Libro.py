import datetime
from PyQt6 import QtWidgets
from PyQt6.QtWidgets import QMessageBox
from modelo.Archivos import Archivos
from modelo.modTransacciones import Transacciones
from modelo.Validaciones import Validar
from modelo.modLibro import Libro
class controladorLibro():
    def __init__(self,vista):
        self.vista=vista
        #se conecta a los botones las interfaces
        self.vista.btnNuevoLibro.clicked.connect(self.NuevoLibro)
        self.vista.btnBuscarLibro.clicked.connect(self.BuscarLibro)
        self.vista.btnModificarLibro.clicked.connect(self.ModificarLibro)
        self.vista.btnEliminarLibro.clicked.connect(self.EliminarLibro)
        self.vista.btnListarLibro.clicked.connect(self.ListarLibros)
        self.vista.btnSalirLibro.clicked.connect(self.SalirLibro)
        self.vista.btnMostrarLibro.clicked.connect(self.MostarLibrosConsultas)

    def Iniciar(self):
        self.vista.show()

    def SalirLibro(self):
        self.vista.close()

    def NuevoLibro(self):
        archivo=Archivos()
        valida=Validar()
        listaLibros=[]
        listaTransaccion=[]
        isbn=self.vista.txtISBNLibro.text()
        titulo=self.vista.txtTituloLibro.text()
        precioCompra=self.vista.txtPrecioCompra.text()
        precioVenta=self.vista.txtPrecioVenta.text()
        cantidad=self.vista.txtCantidadLibro.text()
        datos=[isbn,titulo,precioCompra,precioVenta,cantidad]

        if valida.CamposLlenos(datos)==True:#se valida que todos los campos esten llenos
            if valida.ValidarEnteros(isbn):
                if valida.ValidarEnteros(cantidad)==True:
                    if valida.ValidarPrecio(precioCompra)==True:
                        if valida.ValidarPrecio(precioVenta)==True:
                            if archivo.ExisteArchivo("Libros.dat")==True: #valida que el archivo exista
                                if archivo.BuscarISBN("Libros.dat",isbn)==False:
                                    listaLibros=archivo.LeerArchivo("Libros.dat")
                                    crear=Libro(isbn,titulo,precioCompra,precioVenta,cantidad)
                                    listaLibros.append(crear)
                                    archivo.EscribirArchivo("Libros.dat", listaLibros)#se escribe en el archivo los datos ingresados
                                    if archivo.ExisteArchivo("Transacciones.dat")==True: #valida que el archivo exista
                                        listaTransaccion=archivo.LeerArchivo("Transacciones.dat")#lee el archivo
                                        fecha=datetime.datetime.now()
                                        anio=str(fecha.year)
                                        mes=str(fecha.month)
                                        dia=str(fecha.day)
                                        trans=Transacciones(anio,mes,dia,isbn,"compra")
                                        listaTransaccion.append(trans)
                                        archivo.EscribirArchivo("Transacciones.dat", listaTransaccion)#se escribe en el archivo los datos ingresados
                                    else:
                                        fecha=datetime.datetime.now()
                                        anio=str(fecha.year)
                                        mes=str(fecha.month)
                                        dia=str(fecha.day)
                                        trans=Transacciones(anio,mes,dia,isbn,"compra")
                                        listaTransaccion.append(trans)
                                        archivo.EscribirArchivo("Transacciones.dat", listaTransaccion)#se escribe en el archivo los datos ingresados
                                    QMessageBox.information(self.vista, "LIBROS","Libro Guardado")
                                else:QMessageBox.warning(self.vista, "LIBROS","Libro ya existe")
                            else:
                                crear=Libro(isbn,titulo,precioCompra,precioVenta,cantidad)
                                listaLibros.append(crear)
                                archivo.EscribirArchivo("Libros.dat", listaLibros)#se escribe en el archivo los datos ingresados
                                QMessageBox.information(self.vista, "LIBROS","Libro Guardado")
                        else: QMessageBox.warning(self.vista, "ERROR","Precio Vente incorrecto!")
                    else: QMessageBox.warning(self.vista, "ERROR","Precio Compra incorrecto!")
                else: QMessageBox.warning(self.vista, "ERROR","Cantidad incorrecta!")
            else: QMessageBox.warning(self.vista, "ERROR","ISBN incorrecto!")
        else: QMessageBox.warning(self.vista, "ERROR","Existen campos vacíos!")

    def BuscarLibro(self):
        archivo=Archivos()
        isbn=self.vista.txtISBNLibro.text()
        if isbn!="":
            if archivo.ExisteArchivo("Libros.dat")==True: #valida que el archivo exista
                lista=archivo.BuscarISBN("Libros.dat",isbn)
                if lista!=False:
                    self.vista.txtTituloLibro.setText(lista[1])
                    self.vista.txtPrecioCompra.setText(lista[2])
                    self.vista.txtPrecioVenta.setText(lista[3])
                    self.vista.txtCantidadLibro.setText(lista[4])
                else: QMessageBox.warning(self.vista, "ERROR","No se ha encontrado el libro")
            else:QMessageBox.warning(self.vista, "ERROR","No se han agregado libros")
        else: QMessageBox.warning(self.vista, "ERROR","Campo ISBN Vacío")

    def ModificarLibro(self):
        valida=Validar()
        listaTransacciones=[]
        isbn=self.vista.txtISBNLibro.text()
        titulo=self.vista.txtTituloLibro.text()
        precioCompra=self.vista.txtPrecioCompra.text()
        precioVenta=self.vista.txtPrecioVenta.text()
        cantidad=self.vista.txtCantidadLibro.text()
        datos=[isbn,titulo,precioCompra,precioVenta,cantidad]

        if valida.CamposLlenos(datos)==True:#se valida que todos los campos esten llenos
            if valida.ValidarEnteros(isbn):
                if valida.ValidarEnteros(cantidad)==True:
                    if valida.ValidarPrecio(precioCompra)==True:
                        if valida.ValidarPrecio(precioVenta)==True:
                            self.CambiarDatos(isbn,titulo,precioCompra,precioVenta,cantidad)
                            if archivo.ExisteArchivo("Transacciones.dat")==True: #valida que el archivo exista
                                listaTransaccion=archivo.LeerArchivo("Transacciones.dat")
                                fecha=datetime.datetime.now()
                                anio=str(fecha.year)
                                mes=str(fecha.month)
                                dia=str(fecha.day)
                                trans=Transacciones(anio,mes,dia,isbn,"compra")
                                listaTransaccion.append(trans)
                                archivo.EscribirArchivo("Transacciones.dat", listaTransaccion)#se escribe en el archivo los datos ingresados
                            else:
                                fecha=datetime.datetime.now()
                                anio=str(fecha.year)
                                mes=str(fecha.month)
                                dia=str(fecha.day)
                                trans=Transacciones(anio,mes,dia,isbn,"compra")
                                listaTransacciones.append(trans)
                                archivo.EscribirArchivo("Transacciones.dat", listaTransacciones)#se escribe en el archivo los datos ingresados
                        else: QMessageBox.warning(self.vista, "ERROR","Precio Venta incorrecto!")
                    else: QMessageBox.warning(self.vista, "ERROR","Precio Compra incorrecto!")
                else: QMessageBox.warning(self.vista, "ERROR","Cantidad incorrecta!")
            else: QMessageBox.warning(self.vista, "ERROR","ISBN incorrecto!")
        else: QMessageBox.warning(self.vista, "ERROR","Existen campos vacíos!")

    def CambiarDatos(self,isbn,titulo,precioCompra,precioVenta,cantidad):
        archivo=Archivos()
        indice=archivo.BuscarIndiceISBN("Libros.dat",isbn)
        lista=archivo.LeerArchivo("Libros.dat")#lee el archivo
        lista.pop(indice)
        crear=Libro(isbn,titulo,precioCompra,precioVenta,cantidad)
        lista.append(crear)
        archivo.EscribirArchivo("Libros.dat", lista)#se escribe en el archivo la informacion actuzalizada
        QMessageBox.information(self.vista, "LIBROS","Libro Modificado")

    def CargarDatosEliminar(self):
        archivo=Archivos()
        isbn=self.vista.txtISBNLibro.text()
        if isbn!="":
            if archivo.ExisteArchivo("Libros.dat")==True: #valida que el archivo exista
                lista=archivo.BuscarISBN("Libros.dat",isbn)
                if lista!=False:
                    self.vista.txtTituloLibro.setText(lista[1])
                    self.vista.txtPrecioCompra.setText(lista[2])
                    self.vista.txtPrecioVenta.setText(lista[3])
                    self.vista.txtCantidadLibro.setText(lista[4])
                else: QMessageBox.warning(self.vista, "ERROR","No se ha encontrado el libro")
            else:QMessageBox.warning(self.vista, "ERROR","No se han agregado libros")
        else: QMessageBox.warning(self.vista, "ERROR","Campo ISBN Vacío")

    def EliminarLibro(self):
        archivo=Archivos()
        isbn=self.vista.txtISBNLibro.text()
        if isbn!="":
            indice=archivo.BuscarIndiceISBN("Libros.dat",isbn)
            lista=archivo.LeerArchivo("Libros.dat")#lee el archivo
            lista.pop(indice)
            archivo.EscribirArchivo("Libros.dat", lista)#se escribe en el archivo la informacion actualizada
            QMessageBox.information(self.vista, "LIBROS","Libro Eliminado")
        else:QMessageBox.warning(self.vista, "ERROR","Campo ISBN Vacío")


    def MostarLibrosConsultas(self):
        archivo=Archivos()

        if archivo.ExisteArchivo("Libros.dat")==True:  #valida que el archivo exista
            if self.vista.comboBoxLibro.currentText()=="Más costoso":
                lista=archivo.LeerArchivo("Libros.dat")
            if self.vista.comboBoxLibro.currentText()=="Menos costoso":
                lista=archivo.LeerArchivo("Libros.dat")
            if self.vista.comboBoxLibro.currentText()=="Más vendido":
                lista=archivo.LeerArchivo("Libros.dat")
        else:QMessageBox.warning(self.vista, "ERROR","No se han agregado libros")

    def ListarLibros(self):
        archivo=Archivos()
        row=0
        if archivo.ExisteArchivo("Libros.dat")==True: #valida que el archivo exista
            lista=archivo.LeerArchivo("Libros.dat")#lee el archivo
            self.vista.tabLibro.setRowCount(len(lista))
            for i in lista:
                self.vista.tabLibro.setItem(row,0,QtWidgets.QTableWidgetItem(i.isbn))
                self.vista.tabLibro.setItem(row,1,QtWidgets.QTableWidgetItem(i.titulo))
                self.vista.tabLibro.setItem(row,2,QtWidgets.QTableWidgetItem(i.precioCompra))
                self.vista.tabLibro.setItem(row,3,QtWidgets.QTableWidgetItem(i.precioVenta))
                self.vista.tabLibro.setItem(row,4,QtWidgets.QTableWidgetItem(i.cantidad))
                print(i.isbn,i.titulo,i.precioCompra,i.precioVenta,i.cantidad)
                row=row+1#Ayuda a moverse en la lista
        else: QMessageBox.warning(self.vista, "ERROR","Aún no se han agregado libros")
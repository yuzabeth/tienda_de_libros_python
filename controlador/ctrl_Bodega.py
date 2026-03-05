from PyQt6 import QtWidgets
from modelo.Archivos import Archivos
from modelo.Validaciones import Validar
from modelo.modLibro import Libro
from modelo.modBodega import Bodega
from PyQt6.QtWidgets import QMessageBox

class controladorBodega():
    def __init__(self,vista):
        self.vista=vista
        #se conecta a los botones las interfaces
        self.CargarProveedores()
        self.vista.btnAbastecer.clicked.connect(self.ComprarLibro)
        self.vista.btnSalirBodega.clicked.connect(self.SalirBodega)

    def Iniciar(self):
        self.vista.show()

    def SalirBodega(self):
        self.vista.close()

    def CargarProveedores(self):
        archivo=Archivos()
        if archivo.ExisteArchivo("Proveedores.dat")==True:
            lista=archivo.ObtenerProveedores("Proveedores.dat")
            for i in lista:
                self.vista.comboBoxProveedor.addItem(i)

    def ComprarLibro(self):
        valida=Validar()
        archivo=Archivos()
        isbn=self.vista.txtIsbnBodega.text()
        cantidad=self.vista.txtCantidad.text()
        datos=[isbn,cantidad]#se crea una lista auxiliar con los campos para poder validar
        if valida.CamposLlenos(datos)==True: #se valida que todos los campos esten llenos
            if archivo.ExisteArchivo("Libros.dat")==True:  #valida que el archivo exista
                lista=archivo.BuscarISBN("Libros.dat",isbn) #busca en el archivo el isbn de libro
                if lista!=False:#si esque existe devolverá una lista
                    indice=archivo.BuscarIndiceISBN("Libros.dat",isbn)
                    self.ActualizarListaLibros(lista[0],lista[1],lista[2],lista[3],lista[4],indice,cantidad)
                    self.ListarAbastecer()
                else: QMessageBox.warning(self.vista, "ERROR","No existe el libro ingresado con ese ISBN")
            else: QMessageBox.warning(self.vista, "ERROR","No existen libros agregados")
        else:QMessageBox.warning(self.vista, "ERROR","Existen campos que están vacíos")

    def ActualizarListaLibros(self,isbn,titulo,precioCompra,precioVenta,cantidad,indice,cantidadRestar):
        archivo=Archivos()
        lista=archivo.LeerArchivo("Libros.dat")#leer el archivo Libros
        restar=int(cantidad)-int(cantidadRestar)
        cantidadCambiada=str(restar)
        lista.pop(indice)
        crear=Libro(isbn,titulo,precioCompra,precioVenta,cantidadCambiada)
        lista.append(crear)
        archivo.EscribirArchivo("Libros.dat", lista) #escribe en el archivo la informacion de los libros ingresados
        QMessageBox.information(self.vista, "LIBROS","Libro adquirido exitosamente")
        self.AgregarArchivoCompras(isbn,titulo,precioCompra,precioVenta)

    def AgregarArchivoCompras(self, isbn, titulo, precioCompra, precioVenta):
        archivo=Archivos()
        lista=[]
        if archivo.ExisteArchivo("Compras.dat")==True:
            lista=archivo.LeerArchivo("Compras.dat")#leer el archivo Compras
            crear=Bodega(isbn,titulo,precioCompra,precioVenta)
            lista.append(crear)
            archivo.EscribirArchivo("Compras.dat", lista)#escribe en el archivo la informacion de las compras realizadas
        else:
            crear=Bodega(isbn,titulo,precioCompra,precioVenta)
            lista.append(crear)
            archivo.EscribirArchivo("Compras.dat", lista)#escribe en el archivo la informacion de las compras realizadas

    def ListarAbastecer(self):
        archivo=Archivos()
        row=0
        if archivo.ExisteArchivo("Compras.dat")==True:
            lista=archivo.LeerArchivo("Compras.dat")#leer el archivo Compras
            self.vista.tabBodega.setRowCount(len(lista))
            for i in lista:
                self.vista.tabBodega.setItem(row,0,QtWidgets.QTableWidgetItem(i.isbn))
                self.vista.tabBodega.setItem(row,1,QtWidgets.QTableWidgetItem(i.titulo))
                self.vista.tabBodega.setItem(row,2,QtWidgets.QTableWidgetItem(i.precioCompra))
                self.vista.tabBodega.setItem(row,3,QtWidgets.QTableWidgetItem(i.precioVenta))
                print(i.isbn,i.titulo,i.precioCompra,i.precioVenta)
                row=row+1
        else: QMessageBox.warning(self.vista, "ERROR","Aún no se han agregado libros")
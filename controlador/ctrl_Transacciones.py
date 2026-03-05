from PyQt6 import QtWidgets
from PyQt6.QtWidgets import QMessageBox
from modelo.Archivos import Archivos
class controladorTransaccion():
    def __init__(self,vista):
        self.vista=vista
        #se conecta a los botones las interfaces
        self.vista.btnConsultarTransaccion.clicked.connect(self.ConsultarDatos)
        self.vista.btnSalirTransaccion.clicked.connect(self.SalirDeTransacciones)

    def Iniciar(self):
        self.vista.show()

    def SalirDeTransacciones(self):
        self.vista.close()

    def ConsultarDatos(self):
        archivo=Archivos()
        row=0
        isbn=self.vista.txtTransacciones.text()
        if archivo.ExisteArchivo("Transacciones.dat")==True:
            lista=archivo.LeerArchivo("Transacciones.dat")
            self.vista.tabTransaccion.setRowCount(len(lista))
            for i in lista:
                if i.isbn==isbn:
                    self.vista.tabTransaccion.setItem(row,0,QtWidgets.QTableWidgetItem(i.isbn))
                    self.vista.tabTransaccion.setItem(row,1,QtWidgets.QTableWidgetItem(i.anio))
                    self.vista.tabTransaccion.setItem(row,2,QtWidgets.QTableWidgetItem(i.mes))
                    self.vista.tabTransaccion.setItem(row,3,QtWidgets.QTableWidgetItem(i.dia))
                    self.vista.tabTransaccion.setItem(row,4,QtWidgets.QTableWidgetItem(i.tipo))
                    row=row+1
                else:
                    print("No hay transacciones")
        else:
            QMessageBox.warning(self.vista,"Transacción","No se han hecho Transaccioones")


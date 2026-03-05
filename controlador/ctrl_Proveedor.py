from PyQt6 import QtWidgets
from PyQt6.QtWidgets import QMessageBox
from modelo.Validaciones import Validar
from modelo.Archivos import Archivos
from modelo.modProveedor import Proveedor
class controladorProveedor():
    def __init__(self,vista):
        self.vista=vista
        #se conecta a los botones las interfaces
        self.vista.btnNuevoProveedor.clicked.connect(self.NuevoProveedor)
        self.vista.btnBuscarProveedor.clicked.connect(self.BuscarProveedor)
        self.vista.btnModificarProveedor.clicked.connect(self.ModificarProveedor)
        self.vista.btnEliminarProveedor.clicked.connect(self.EliminarProveedor)
        self.vista.btnListarProveedor.clicked.connect(self.ListarProveedores)
        self.vista.btnSalirProveedor.clicked.connect(self.SalirProveedor)

    def Iniciar(self):
        self.vista.show()

    def SalirProveedor(self):
        self.vista.close()

    def NuevoProveedor(self):
        var=Validar()
        archivo=Archivos()
        listaProveedores=[]
        nombre=self.vista.txtNombreProveedor.text()
        apellido=self.vista.txtApellidoProveedor.text()
        direccion=self.vista.txtDireccionProveedor.text()
        telefono=self.vista.txtTelefonoProveedor.text()
        correo=self.vista.txtCorreoProveedor.text()
        if self.vista.comboBox.currentText()=="Cédula": #campo cedula tiene valor, ruc=0
            cedula=self.vista.txtCedulaProveedor.text() #lee la cedula del campo txt
            datos=[cedula,nombre,apellido,direccion,telefono,correo] #se crea una lista auxiliar con los campos
            if var.CamposLlenos(datos)==True: #todos los campos estén llenos
                if len(cedula)==10 and var.ValidaCedula(cedula)==True: #cedula valida
                    if var.ValidarEnteros(telefono)==True:
                        if var.ValidarLetras(nombre)==True and var.ValidarLetras(apellido)==True:
                            if archivo.ExisteArchivo("Proveedores.dat")==True:
                                if archivo.BuscarArchivo("Proveedores.dat", cedula)==False:
                                    listaProveedores=archivo.LeerArchivo("Proveedores.dat")
                                    crear=Proveedor(cedula,0,nombre,apellido,direccion,telefono,correo)
                                    listaProveedores.append(crear)
                                    archivo.EscribirArchivo("Proveedores.dat", listaProveedores)
                                    QMessageBox.information(self.vista, "PROVEEDORES","Proveedor Guardado")
                                else: QMessageBox.information(self.vista, "PROVEEDORES","Proveedor ya existe")
                            if archivo.ExisteArchivo("Proveedores.dat")==False:
                                crear=Proveedor(cedula,0,nombre,apellido,direccion,telefono,correo)
                                listaProveedores.append(crear)
                                archivo.EscribirArchivo("Proveedores.dat", listaProveedores)
                                QMessageBox.information(self.vista, "PROVEEDOR","Proveedor Guardado")
                        else: QMessageBox.warning(self.vista, "ERROR","Nombres o Apellidos no válidos!")
                    else: QMessageBox.warning(self.vista, "ERROR","Teléfono no valido!")
                else: QMessageBox.warning(self.vista, "ERROR","Cédula no valida!")
            else: QMessageBox.warning(self.vista, "ERROR","Existen campos que están vacíos!")

        if self.vista.comboBox.currentText()=="Ruc": #Campo ruc tiene valor, cedula=0
            ruc=self.vista.txtCedulaProveedor.text() #lee el ruc del campo txt
            datos=[ruc,nombre,apellido,direccion,telefono,correo] #se crea una lista auxiliar con los campos
            if var.CamposLlenos(datos)==True: #todos los campos estén llenos
                if var.ValidaRuc(ruc)==True: #ruc
                    if var.ValidarEnteros(telefono)==True:
                        if var.ValidarLetras(nombre)==True and var.ValidarLetras(apellido)==True:
                            if archivo.ExisteArchivo("Proveedores.dat")==True:
                                if archivo.BuscarArchivo("Proveedores.dat", ruc)==False:
                                    listaProveedores=archivo.LeerArchivo("Proveedores.dat")
                                    crear=Proveedor(0,ruc,nombre,apellido,direccion,telefono,correo)
                                    listaProveedores.append(crear)
                                    archivo.EscribirArchivo("Proveedores.dat", listaProveedores)
                                    QMessageBox.information(self.vista, "PROVEEDORES","Proveedor Guardado")
                                else: QMessageBox.information(self.vista, "PROVEEDORES","Proveedor Ya existe")
                            if archivo.ExisteArchivo("Proveedores.dat")==False:
                                crear=Proveedor(0,ruc,nombre,apellido,direccion,telefono,correo)
                                listaProveedores.append(crear)
                                archivo.EscribirArchivo("Proveedores.dat", listaProveedores)
                                QMessageBox.information(self.vista, "PROVEEDORES","Proveedor Guardado")
                        else: QMessageBox.warning(self.vista, "ERROR","Nombres o Apellidos no válidos!")
                    else: QMessageBox.warning(self.vista, "ERROR","Teléfono no valido!")
                else: QMessageBox.warning(self.vista, "ERROR","Ruc no valido!")
            else: QMessageBox.warning(self.vista, "ERROR","Existen campos que están vacíos!")

    def BuscarProveedor(self):
        valida=Validar()
        archivo=Archivos()
        CedRuc=self.vista.txtCedulaProveedor.text()
        if self.vista.comboBox.currentText()=="Cédula":
            if valida.TextoLlenos(CedRuc)==True:
                if archivo.ExisteArchivo("Proveedores.dat")==True:
                    lista=archivo.BuscarArchivo("Proveedores.dat", CedRuc)
                    if lista==False:
                        QMessageBox.information(self.vista, "ERROR","No existe el proveedor con esa cédula!")
                    else:#se manda a mostrar los datos ya encontrados para modificarlos
                        self.vista.txtNombreProveedor.setText(lista[1])
                        self.vista.txtApellidoProveedor.setText(lista[2])
                        self.vista.txtDireccionProveedor.setText(lista[3])
                        self.vista.txtTelefonoProveedor.setText(lista[4])
                        self.vista.txtCorreoProveedor.setText(lista[5])
                else: QMessageBox.warning(self.vista, "ERROR","Aun no se han creado Proveedores!")
            else: QMessageBox.warning(self.vista, "ERROR","El Campo de cedula está vacío!")

        if self.vista.comboBox.currentText()=="Ruc":
            if valida.TextoLlenos(CedRuc)==True:
                if archivo.ExisteArchivo("Proveedores.dat")==True:
                    lista=archivo.BuscarArchivo("Proveedores.dat", CedRuc)
                    if lista==False:
                        QMessageBox.information(self.vista, "ERROR","No existe el proveedor con ese Ruc!")
                    else:#se manda a mostrar los datos ya encontrados para modificarlos
                        self.vista.txtNombreProveedor.setText(lista[1])
                        self.vista.txtApellidoProveedor.setText(lista[2])
                        self.vista.txtDireccionProveedor.setText(lista[3])
                        self.vista.txtTelefonoProveedor.setText(lista[4])
                        self.vista.txtCorreoProveedor.setText(lista[5])
                else: QMessageBox.warning(self.vista, "ERROR","Aun no se han creado Proveedores!")
            else: QMessageBox.warning(self.vista, "ERROR","El Campo de Ruc está vacío!")

    def CambiarDatos(self,cedula,ruc,nombre,apellido,direccion,telefono,correo):
        archivo=Archivos()
        if ruc==0:
            indice=archivo.BuscarIndice("Proveedores.dat",cedula)
            lista=archivo.LeerArchivo("Proveedores.dat")
            lista.pop(indice)
            crear=Proveedor(cedula,ruc,nombre,apellido,direccion,telefono,correo)
            lista.append(crear)
            archivo.EscribirArchivo("Proveedores.dat", lista)
            QMessageBox.information(self.vista, "PROVEEDORES","Proveedor Actualizado")
        if cedula==0:
            indice=archivo.BuscarIndice("Proveedores.dat",ruc)
            lista=archivo.LeerArchivo("Proveedores.dat")
            lista.pop(indice)
            crear=Proveedor(cedula,ruc,nombre,apellido,direccion,telefono,correo)
            lista.append(crear)
            archivo.EscribirArchivo("Proveedores.dat", lista)
            QMessageBox.information(self.vista, "PROVEEDORES","Proveedor Actualizado")

    def ModificarProveedor(self):
        var=Validar()
        nombre=self.vista.txtNombreProveedor.text()
        apellido=self.vista.txtApellidoProveedor.text()
        direccion=self.vista.txtDireccionProveedor.text()
        telefono=self.vista.txtTelefonoProveedor.text()
        correo=self.vista.txtCorreoProveedor.text()

        if self.vista.comboBox.currentText()=="Cédula": #campo cedula tiene valor, ruc=0
            cedula=self.vista.txtCedulaProveedor.text() #lee la cedula del campo txt
            datos=[cedula,nombre,apellido,direccion,telefono,correo] #se crea una lista auxiliar con los campos
            if var.CamposLlenos(datos)==True: #todos los campos estén llenos
                if len(cedula)==10 and var.ValidaCedula(cedula)==True: #cedula valida
                    if var.ValidarEnteros(telefono)==True:
                        if var.ValidarLetras(nombre)==True and var.ValidarLetras(apellido)==True:
                            self.CambiarDatos(cedula,0,nombre,apellido,direccion,telefono,correo)

                        else: QMessageBox.warning(self.vista, "ERROR","Nombres o Apellidos no válidos!")
                    else: QMessageBox.warning(self.vista, "ERROR","Teléfono no valido!")
                else: QMessageBox.warning(self.vista, "ERROR","Cedula no valida!")
            else: QMessageBox.warning(self.vista, "ERROR","Existen campos que están vacíos!")

        if self.vista.comboBox.currentText()=="Ruc": #Campo ruc tiene valor, cedula=0
            ruc=self.vista.txtCedulaProveedor.text() #lee el ruc del campo txt
            datos=[ruc,nombre,apellido,direccion,telefono,correo] #se crea una lista auxiliar con los campos
            if var.CamposLlenos(datos)==True: #todos los campos estén llenos
                if   var.ValidaRuc(ruc)==True: #ruc valida
                    if var.ValidarEnteros(telefono)==True:
                        if var.ValidarLetras(nombre)==True and var.ValidarLetras(apellido)==True:
                            self.CambiarDatos(0,ruc,nombre,apellido,direccion,telefono,correo)
                        else: QMessageBox.warning(self.vista, "ERROR","Nombres o Apellidos no válidos!")
                    else: QMessageBox.warning(self.vista, "ERROR","Teléfono no valido!")
                else: QMessageBox.warning(self.vista, "ERROR","Ruc no valido!")
            else: QMessageBox.warning(self.vista, "ERROR","Existen campos que están vacíos!")

    def ListarProveedores(self):
        archivo=Archivos()
        row=0
        if self.vista.comboBox.currentText()=="Cédula":
            if archivo.ExisteArchivo("Proveedores.dat")==True:
                lista=archivo.LeerArchivo("Proveedores.dat")
                self.vista.tabProveedor.setRowCount(len(lista))
                for i in lista:
                    self.vista.tabProveedor.setItem(row,0,QtWidgets.QTableWidgetItem(i.cedula or i.ruc))
                    self.vista.tabProveedor.setItem(row,1,QtWidgets.QTableWidgetItem(i.nombre))
                    self.vista.tabProveedor.setItem(row,2,QtWidgets.QTableWidgetItem(i.apellido))
                    self.vista.tabProveedor.setItem(row,3,QtWidgets.QTableWidgetItem(i.direccion))
                    self.vista.tabProveedor.setItem(row,4,QtWidgets.QTableWidgetItem(i.telefono))
                    self.vista.tabProveedor.setItem(row,5,QtWidgets.QTableWidgetItem(i.correo))
                    print(i.cedula,i.nombre,i.apellido,i.direccion,i.telefono,i.correo)
                    row=row+1#Ayuda a moverse en la lista
            else: QMessageBox.warning(self.vista, "ERROR","Aún no se han agregado Proveedores")

    def EliminarProveedor(self):
        archivo=Archivos()
        cedula=self.vista.txtCedRucEliminar.text()
        if cedula=="":
            QMessageBox.warning(self.vista, "PROVEEDORES","Campos vacíos")
        else:
            if self.vista.comboBox.currentText()=="Cédula":
                indice=archivo.BuscarIndice("Proveedores.dat",cedula)
                lista=archivo.LeerArchivo("Proveedores.dat")
                lista.pop(indice)
                archivo.EscribirArchivo("Proveedores.dat", lista)
                QMessageBox.information(self.vista, "PROVEEDORES","Proveedor Eliminado")

            if self.vista.comboBox.currentText()=="Ruc":
                indice=archivo.BuscarIndice("Proveedores.dat",cedula)
                lista=archivo.LeerArchivo("Proveedores.dat")
                lista.pop(indice)
                archivo.EscribirArchivo("Proveedores.dat", lista)
                QMessageBox.information(self.vista, "PROVEEDORES","Proveedor Eliminado")

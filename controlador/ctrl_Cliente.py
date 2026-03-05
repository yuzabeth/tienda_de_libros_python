from PyQt6 import QtWidgets
from PyQt6.QtWidgets import QMessageBox
from modelo.Validaciones import Validar
from modelo.Archivos import Archivos
from modelo.modCliente import Cliente

class controladorCliente():
        def __init__(self,vista):
                self.vista=vista
                #botones de accion de la interfaz
                self.vista.btnNuevoCliente.clicked.connect(self.NuevoCliente)
                self.vista.btnBuscarCliente.clicked.connect(self.BuscarCliente)
                self.vista.btnModificarCliente.clicked.connect(self.ModificarCliente)
                self.vista.btnEliminarCliente.clicked.connect(self.EliminarCliente)
                self.vista.btnListarCliente.clicked.connect(self.ListarCliente)
                self.vista.btnSalirCliente.clicked.connect(self.SalirCliente)

        def Iniciar(self):
                self.vista.show()

        def SalirCliente(self): #cierra la interfaz
                self.vista.close()

        def NuevoCliente(self):
                var=Validar()
                archivo=Archivos()
                listaClientes=[]
                #se ingresa en los textos los datos pedidos
                nombre=self.vista.txtNombreCliente.text()
                apellido=self.vista.txtApellidoCliente.text()
                direccion=self.vista.txtDireccionCliente.text()
                telefono=self.vista.txtTelefonoCliente.text()
                correo=self.vista.txtCorreoCliente.text()
                if self.vista.comboBoxCedRuc.currentText()=="Cédula": #ruc=0
                        cedula=self.vista.txtCedulaCliente.text()
                        datos=[cedula,nombre,apellido,direccion,telefono,correo] #se crea una lista auxiliar con los campos para poder validar
                        if var.CamposLlenos(datos)==True: #se valida que todos los campos esten llenos
                                if len(cedula)==10 and var.ValidaCedula(cedula)==True: #cedula valida
                                        if var.ValidarEnteros(telefono)==True:#valida que se ingrese solo numeros
                                                if var.ValidarLetras(nombre)==True and var.ValidarLetras(apellido)==True: #valida que se ingrese solo letras
                                                        if archivo.ExisteArchivo("Clientes.dat")==True: #valida que el archivo exista
                                                                if archivo.BuscarArchivo("Clientes.dat", cedula)==False:#busca el archivo que contiene a los clientes
                                                                        listaClientes=archivo.LeerArchivo("Clientes.dat")
                                                                        crear=Cliente(cedula,0,nombre,apellido,direccion,telefono,correo)
                                                                        listaClientes.append(crear)
                                                                        archivo.EscribirArchivo("Clientes.dat", listaClientes)
                                                                        QMessageBox.information(self.vista, "CLIENTES","Cliente guardado exitosamente")
                                                                else: QMessageBox.information(self.vista, "CLIENTES","Cliente ingresado ya existe")
                                                else: QMessageBox.warning(self.vista, "ERROR","Nombres o Apellidos no son válidos")
                                        else: QMessageBox.warning(self.vista, "ERROR","Teléfono no valido!")
                                else: QMessageBox.warning(self.vista, "ERROR","Cédula no es válida!")
                        else: QMessageBox.warning(self.vista, "ERROR","Existen campos que están vacíos!")

                if self.vista.comboBoxCedRuc.currentText()=="Ruc": # cedula=0
                        ruc=self.vista.txtCedulaCliente.text()
                        datos=[ruc,nombre,apellido,direccion,telefono,correo]  #se crea una lista auxiliar con los campos para poder validar
                        if var.CamposLlenos(datos)==True:
                                if var.ValidaRuc(ruc)==True: #se valida el ruc
                                        if var.ValidarEnteros(telefono)==True:#se valida que sean enteros
                                                if var.ValidarLetras(nombre)==True and var.ValidarLetras(apellido)==True: #se valida que sean solo letras
                                                        if archivo.ExisteArchivo("Clientes.dat")==True: #comprueba existencia de archivos
                                                                if archivo.BuscarArchivo("Clientes.dat", ruc)==False: #busca el archivo que contiene a los clientes
                                                                        listaClientes=archivo.LeerArchivo("Clientes.dat")
                                                                        crear=Cliente(0,ruc,nombre,apellido,direccion,telefono,correo)
                                                                        listaClientes.append(crear)
                                                                        archivo.EscribirArchivo("Clientes.dat", listaClientes) #se escribe y se guarda los clientes ingresados
                                                                        QMessageBox.information(self.vista, "CLIENTES","Cliente guardado exitosamente")
                                                                else: QMessageBox.information(self.vista, "CLIENTES","Cliente Ya existe")
                                                        if archivo.ExisteArchivo("Clientes.dat")==False:
                                                                crear=Cliente(0,ruc,nombre,apellido,direccion,telefono,correo)
                                                                listaClientes.append(crear)
                                                                archivo.EscribirArchivo("Clientes.dat", listaClientes)#se escribe y se guarda los clientes ingresados
                                                                QMessageBox.information(self.vista, "CLIENTES","Cliente guardado exitosamente")
                                                else: QMessageBox.warning(self.vista, "ERROR","Nombres o Apellidos no válidos")
                                        else: QMessageBox.warning(self.vista, "ERROR","Teléfono no valido")
                                else: QMessageBox.warning(self.vista, "ERROR","Ruc no valido")
                        else: QMessageBox.warning(self.vista, "ERROR","Existen campos que están vacíos")

        def BuscarCliente(self):
                valida=Validar()
                archivo=Archivos()
                CedRuc=self.vista.txtCedulaCliente.text()
                if self.vista.comboBoxCedRuc.currentText()=="Cédula":
                        if valida.TextoLlenos(CedRuc)==True:
                                if archivo.ExisteArchivo("Clientes.dat")==True:#comprueba existencia de archivos
                                        lista=archivo.BuscarArchivo("Clientes.dat", CedRuc)#busca el archivo que contiene a los clientes
                                        if lista==False:
                                                QMessageBox.information(self.vista, "ERROR","No existe el cliente con la cédula ingresada")
                                        else:#se muestra los datos para modificarlos
                                                self.vista.txtNombreCliente.setText(lista[1])
                                                self.vista.txtApellidoCliente.setText(lista[2])
                                                self.vista.txtDireccionCliente.setText(lista[3])
                                                self.vista.txtTelefonoCliente.setText(lista[4])
                                                self.vista.txtCorreoCliente.setText(lista[5])
                                else: QMessageBox.warning(self.vista, "ERROR","Aun no se han creado clientes")
                        else: QMessageBox.warning(self.vista, "ERROR","El Campo de cédula está vacío")

                if self.vista.comboBoxCedRuc.currentText()=="Ruc":
                        if valida.TextoLlenos(CedRuc)==True:
                                if archivo.ExisteArchivo("Clientes.dat")==True:#comprueba existencia de archivos
                                        lista=archivo.BuscarArchivo("Clientes.dat", CedRuc)#busca el archivo que contiene a los clientes
                                        if lista==False:
                                                QMessageBox.information(self.vista, "ERROR","No existe el cliente con el Ruc ingresado")
                                        else:
                                                #se muestra los datos para modificarlos
                                                self.vista.txtNombreCliente.setText(lista[1])
                                                self.vista.txtApellidoCliente.setText(lista[2])
                                                self.vista.txtDireccionCliente.setText(lista[3])
                                                self.vista.txtTelefonoCliente.setText(lista[4])
                                                self.vista.txtCorreoCliente.setText(lista[5])
                                else: QMessageBox.warning(self.vista, "ERROR","Aun no se han creado Clientes!")
                        else: QMessageBox.warning(self.vista, "ERROR","El Campo de Ruc está vacío!")

        def CambiarDatos(self,cedula,ruc,nombre,apellido,direccion,telefono,correo):
                archivo=Archivos()
                if ruc==0:
                        indice=archivo.BuscarIndice("Clientes.dat",cedula)
                        lista=archivo.LeerArchivo("Clientes.dat")
                        lista.pop(indice)
                        crear=Cliente(cedula,ruc,nombre,apellido,direccion,telefono,correo)
                        lista.append(crear)
                        archivo.EscribirArchivo("Clientes.dat", lista)#se escribe y se actualiza los clientes ingresados
                        QMessageBox.information(self.vista, "CLIENTES","Cliente actualizado exitosamente")
                if cedula==0:
                        indice=archivo.BuscarIndice("Clientes.dat",ruc)
                        lista=archivo.LeerArchivo("Clientes.dat")
                        lista.pop(indice)
                        crear=Cliente(cedula,ruc,nombre,apellido,direccion,telefono,correo)
                        lista.append(crear)
                        archivo.EscribirArchivo("Clientes.dat", lista)#se escribe y se actualiza los clientes ingresados
                        QMessageBox.information(self.vista, "CLIENTES","Cliente actualizado exitosamente")

        def ModificarCliente(self):
                var=Validar()
                nombre=self.vista.txtNombreCliente.text()
                apellido=self.vista.txtApellidoCliente.text()
                direccion=self.vista.txtDireccionCliente.text()
                telefono=self.vista.txtTelefonoCliente.text()
                correo=self.vista.txtCorreoCliente.text()

                if self.vista.comboBoxCedRuc.currentText()=="Cédula":  #ruc=0
                        cedula=self.vista.txtCedulaCliente.text()
                        datos=[cedula,nombre,apellido,direccion,telefono,correo]
                        if var.CamposLlenos(datos)==True:
                                if len(cedula)==10 and var.ValidaCedula(cedula)==True:
                                        if var.ValidarEnteros(telefono)==True:
                                                if var.ValidarLetras(nombre)==True and var.ValidarLetras(apellido)==True:
                                                        self.CambiarDatos(cedula,0,nombre,apellido,direccion,telefono,correo)
                                                else: QMessageBox.warning(self.vista, "ERROR","Nombres o Apellidos no válidos")
                                        else: QMessageBox.warning(self.vista, "ERROR","Teléfono no valido")
                                else: QMessageBox.warning(self.vista, "ERROR","Cédula no valida")
                        else: QMessageBox.warning(self.vista, "ERROR","Existen campos que están vacíos")

                if self.vista.comboBoxCedRuc.currentText()=="Ruc":
                        ruc=self.vista.txtCedulaCliente.text() #
                        datos=[ruc,nombre,apellido,direccion,telefono,correo]
                        if var.CamposLlenos(datos)==True:
                                if   var.ValidaRuc(ruc)==True:
                                        if var.ValidarEnteros(telefono)==True:
                                                if var.ValidarLetras(nombre)==True and var.ValidarLetras(apellido)==True:
                                                        self.CambiarDatos(0,ruc,nombre,apellido,direccion,telefono,correo) #se actualiza los datos del cliente
                                                else: QMessageBox.warning(self.vista, "ERROR","Nombres o Apellidos no válidos")
                                        else: QMessageBox.warning(self.vista, "ERROR","Teléfono no valido")
                                else: QMessageBox.warning(self.vista, "ERROR","Ruc no valido")
                        else: QMessageBox.warning(self.vista, "ERROR","Existen campos que están vacíos")

        def ListarCliente(self): #carga en la tabla
                archivo=Archivos()
                row=0
                if self.vista.comboBoxCedRuc.currentText()=="Cédula":
                        if archivo.ExisteArchivo("Clientes.dat")==True:#comprueba existencia de archivos
                                lista=archivo.LeerArchivo("Clientes.dat")
                                self.vista.tabCliente.setRowCount(len(lista))
                                for i in lista:
                                        self.vista.tabCliente.setItem(row,0,QtWidgets.QTableWidgetItem(i.cedula or i.ruc))
                                        self.vista.tabCliente.setItem(row,1,QtWidgets.QTableWidgetItem(i.nombre))
                                        self.vista.tabCliente.setItem(row,2,QtWidgets.QTableWidgetItem(i.apellido))
                                        self.vista.tabCliente.setItem(row,3,QtWidgets.QTableWidgetItem(i.direccion))
                                        self.vista.tabCliente.setItem(row,4,QtWidgets.QTableWidgetItem(i.telefono))
                                        self.vista.tabCliente.setItem(row,5,QtWidgets.QTableWidgetItem(i.correo))
                                        print(i.cedula,i.nombre,i.apellido,i.direccion,i.telefono,i.correo)
                                        row=row+1#Ayuda a moverse en la lista
                        else: QMessageBox.warning(self.vista, "ERROR","Aún no se han agregado Clientes")

        def EliminarCliente(self):
                archivo=Archivos()
                cedula=self.vista.txtCedulaCliente.text()
                if cedula=="":
                        QMessageBox.warning(self.vista, "CLIENTES","Campos vacíos")
                else:
                        if self.vista.comboBoxCedRuc.currentText()=="Cédula":
                                indice=archivo.BuscarIndice("Clientes.dat",cedula)
                                lista=archivo.LeerArchivo("Clientes.dat")
                                lista.pop(indice)
                                archivo.EscribirArchivo("Clientes.dat", lista)#se actualiza  los clientes ingresados
                                QMessageBox.information(self.vista, "CLIENTES","Cliente eliminado exitosamente")

                        if self.vista.comboBoxCedRuc.currentText()=="Ruc":
                                indice=archivo.BuscarIndice("Clientes.dat",cedula)
                                lista=archivo.LeerArchivo("Clientes.dat")
                                lista.pop(indice)
                                archivo.EscribirArchivo("Clientes.dat", lista)#se actualiza  los clientes ingresados
                                QMessageBox.information(self.vista, "CLIENTES","Cliente eliminado exitosamente")
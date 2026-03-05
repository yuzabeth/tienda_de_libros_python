import os
import pickle

class Archivos():
    def __init__(self):
        pass

    #METODOS PARA MANEJO DE ARCHIVOS
    def ExisteArchivo(self, nombreArchivo):  # verifica que el archivo que se llama exista
        if os.path.isfile(nombreArchivo)==True:
            return True
        else:
            return False

    def EscribirArchivo(self, nombreArchivo, lista): #se escribe sobre el archivo que se llama
        with open(nombreArchivo,"wb") as f:
            pickle.dump(lista,f)

    def LeerArchivo(self,nombreArchivo): #lee el archivo que se llame
        lista=[]
        with open(nombreArchivo,"rb") as l:
            lista=pickle.load(l)
        return lista

    def BuscarArchivo(self, nombreArchivo, atributo): #busca en el archivo
        lista=self.LeerArchivo(nombreArchivo)
        listaauxiliar=[]
        for i in lista:
            if i.cedula==atributo:
                listaauxiliar=[i.cedula,i.nombre,i.apellido,i.direccion,i.telefono,i.correo]
                return listaauxiliar
            if i.ruc==atributo:
                listaauxiliar=[i.cedula,i.ruc,i.nombre,i.apellido,i.direccion,i.telefono,i.correo]
                return listaauxiliar
        return False

    def BuscarIndice(self,nombreArchivo,atributo):
        lista=self.LeerArchivo(nombreArchivo)
        aux=0
        for i in lista:
            if i.cedula==atributo:
                return aux
            aux+=1
        return False

    #METODOS PARA MANEJO DE ADMINISTRACION DE LIBROS

    def BuscarProveedor(self,nombreArchivo,cedruc):
        lista=self.LeerArchivo(nombreArchivo)
        for i in lista:
            if i.cedula==cedruc or i.ruc==cedruc:
                return True
        return False

    def BuscarISBN(self,nombreArchivo,atributo):
        lista=self.LeerArchivo(nombreArchivo)
        listaauxiliar=[]
        for i in lista:
            if i.isbn==atributo:
                listaauxiliar=[i.isbn,i.titulo,i.precioCompra,i.precioVenta,i.cantidad]
                return listaauxiliar
        return False

    def BuscarIndiceISBN(self,nombreArchivo,atributo):
        lista=self.LeerArchivo(nombreArchivo)
        aux=0
        for i in lista:
            if i.isbn==atributo:
                return aux
            aux+=1
        return False

    #METODOS PARA MANEJO DE BODEGA

    def ObtenerProveedores(self, nombreArchivo):
        lista=self.LeerArchivo(nombreArchivo)
        listaauxiliar=[]
        for i in lista:
            listaauxiliar.append(i.nombre)
        return listaauxiliar

    def VerificaCantidad(self,nombreArchivo,isbn,cantidad):
        lista=self.LeerArchivo(nombreArchivo)
        for i in lista:
            if i.isbn==isbn:
                if cantidad<=int(i.cantidad):
                    return True
        return False

    def ObtenerCantidad(self, nombreArchivo, isbn):
        lista=self.LeerArchivo("Libros.dat")
        for i in lista:
            if i.isbn==isbn:
                return i.cantidad
        return False

    def ObtenerPrecio(self, nombreArchivo, isbn):
        lista=self.LeerArchivo("Libros.dat")
        for i in lista:
            if i.isbn==isbn:
                return i.precioVenta
        return False

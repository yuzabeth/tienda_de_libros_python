class Validar:
    def __init__(self):
        pass
    #VALIDACION DE IDENTIFICACIONES
    def ValidaCedula(self,cedula):
        par = cedula[::2]
        impar = cedula[1:8:2]
        return int(cedula[9]) == 10 - sum(list(map(lambda x: x*2-9 , filter(lambda x:x*2 >9 ,[int(par[i])for i in range(5)])))  + list(map(lambda x: x*2 , filter(lambda x:x*2 <9, [int(par[i])for i in range(5)])))  +  list([int(impar[i])for i in range(4)])) % 10

    def ValidaRuc(self,ruc):
        verificador = [4, 3, 2, 7, 6, 5, 4, 3, 2, 1]
        verificadorPublicos = [3, 2, 7, 6, 5, 4, 3, 2, 1]
        validacionRucSinCedula= lambda id: sum([int(id[i])*verificador[i] for i in range(10)])%11 ==0 and len(id)==13
        validacionRucPublicos= lambda id: sum([int(id[i])*verificadorPublicos[i] for i in range(9)])%11 ==0 and len(id)==13

        if int(ruc[2])>=0 and int(ruc[2])<=5  and len(ruc)==13:
            return True
        elif int(ruc[2])==6 and validacionRucPublicos(ruc):
            return True
        elif int(ruc[2])==9 and validacionRucSinCedula(ruc):
            return True
        else:
            return False

    #VALIDACIONES DE LOS CUADROS DE TEXTOS
    def CamposLlenos(self, lista):
        for x in lista:
            if x=="":
                return False
        return True

    def TextoLlenos(self, texto):
        if texto=="":
            return False
        return True

    #VALIDACION DE DATOS INGRESADOS
    def ValidarEnteros(self, telefono):
        return telefono.isdigit()

    def ValidarLetras(self, texto):
        for i in range(len(texto)):
            if texto[i].isdigit()==True:
                return False
        return True

    def ValidarPrecio(self, texto):
        for i in range(len(texto)):
            if texto[i].isalpha()==True:
                return False
        return True

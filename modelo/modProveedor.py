from modelo.modPersona import Persona
class Proveedor(Persona):
    def __init__(self,cedula,ruc,nombre,apellido,direccion,telefono,correo):
        Persona.__init__(self,cedula,nombre,apellido,direccion,telefono,correo)
        self.ruc=ruc

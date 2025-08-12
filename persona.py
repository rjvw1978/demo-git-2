class Persona: 
    def __init__(self,nombre, apellido, dni):
        self.__nombre=nombre
        self.__apellido=apellido
        self.__dni=dni

    def get_nombre(self):
        return self.__nombre
    
    def set_nombre(self, nombre):
        if (nombre!=""):
            self.__nombre=nombre
        else:
            return "Error: Debe ingresar el dato"

    def saludar(self):
        return f"Hola. Mi nombre es {self.__nombre}"
    
    def __str__(self):
        return f"Nombre: {self.get_nombre()} Apellido: {self.__apellido} Dni:{self.__dni}"

    

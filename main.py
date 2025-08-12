from persona import Persona


ana=Persona("Ana","López","4544444")
juan=Persona("Juan", "Perez","454545454")
#ana.nombre="Laura" #funciona??
ana.set_nombre("Laura")
print(ana.set_nombre(""))
print(ana.saludar()) 
print(juan.saludar())   
print(ana)
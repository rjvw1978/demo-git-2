from persona import Persona

# main.py
# This script creates instances of the Persona class and demonstrates its methods.
ana=Persona("Ana","López","4544444")
juan=Persona("Juan", "Perez","454545454")
jorgelina=Persona("Jorgelina", "Gómez", "12345678")

ana.set_nombre("Laura")
print(ana.set_nombre(""))
print(ana.saludar()) 
print(juan.saludar())   
print(ana)
print(juan)
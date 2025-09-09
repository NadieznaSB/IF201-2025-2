from abc import ABC, abstractmethod

class Empleado (ABC): 
    def __init__(self, nombre: str, salario_base:float):
        self.nombre= nombre
        self.salario_base = salario_base
        
    @abstractmethod
    def calcular_salario(self):
        """Debe ser implementado en las clases derivadas"""
        pass 
    
    def mostar_información(self):
        print(f'Empleado: {self.nombre} | salario base: {self.salario_base}')
    
if '_name_' == '_main_':
    obj = Empleado('Juan' , 1000)
    obj.mostar_información()
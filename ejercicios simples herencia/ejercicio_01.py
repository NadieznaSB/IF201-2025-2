class Estudiante(Persona):
    def __init__(self, nombre:str, edad: int, carrera:str):
        super().__init__(nombre, edad)
        self.carrera = carrera
        
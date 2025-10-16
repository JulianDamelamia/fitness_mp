from typing import List
from domain.gimnasio.musculo import Musculo
class Ejercicio:
    def __init__(self, nombre: str, principales: List[Musculo], secundarios: List[Musculo]):
        self.nombre = nombre
        self.musculos_principales = principales
        self.musculos_secundarios = secundarios

    def __str__(self):
        return self.nombre
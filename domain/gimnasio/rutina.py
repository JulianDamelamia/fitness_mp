from domain.gimnasio.sesion import Sesion
from typing import List

class Rutina:
    def __init__(self, nombre:str, id:int, id_creador:int, sesiones: List[Sesion] = [], nivel_dificultad: str = None):
        self.nombre = nombre
        self.id = id
        self.id_creador = id_creador
        self.sesiones = sesiones
        self.nivel_dificultad = nivel_dificultad  # Puede ser 'Principiante', 'Intermedio', 'Avanzado', TO:DO enum

    def agregar_sesion(self, sesion: Sesion):
        self.sesiones.append(sesion)
    
    def calcular_duracion_total(self):
        pass
    
    def calcular_grupos_musculares(self):
        pass
    
    def __str__(self):
        sesiones_str = "\n ".join(str(s) for s in self.sesiones)
        return f"{self.nombre}\n {sesiones_str}"
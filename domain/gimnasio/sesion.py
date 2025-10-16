from domain.gimnasio.ejercicio import Ejercicio

from typing import List
class Sesion:
    def __init__(self, nombre:str):
        self.nombre = nombre
        self.series = dict()  # {ejercicio: (reps, series)}

    def agregar_series(self, ejercicio: Ejercicio, n_reps: int, n_series: int = 1):
        self.series[ejercicio] = (n_reps, n_series)

    def calcular_grupos_musculares(self):
        pass

    def calcular_duracion_total(self):
        pass

    def __str__(self):
        ejercicios_str = "\n  ".join(f"{k}: {v[0]} reps, {v[1]} series" for k, v in self.series.items())
        return f"Sesión: {self.nombre}\n  {ejercicios_str}"

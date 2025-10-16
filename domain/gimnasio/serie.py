from domain.gimnasio.ejercicio import Ejercicio
class Serie:
    def __init__(self, ejercicio: Ejercicio, reps: int):
        self.ejercicio = ejercicio
        self.reps = reps
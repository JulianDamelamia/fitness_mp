# domain/factory.py
from domain.gimnasio.ejercicio import Ejercicio
from domain.gimnasio.musculo import Musculo
import json
with open("data/ejercicios.json", "r", encoding="utf-8") as f:
    catalogo_ejercicios = json.load(f)

class EjercicioFactory:
    _catalogo = catalogo_ejercicios
    @classmethod
    def crear(cls, nombre: str) -> Ejercicio:
        key = nombre.lower().replace(" ", "_")
        if key not in cls._catalogo:
            raise ValueError(f"Ejercicio '{nombre}' no encontrado en el catálogo.")
        datos = cls._catalogo[key]
        return Ejercicio(nombre, datos["principales"], datos["secundarios"])

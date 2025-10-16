from enum import Enum

class Musculo(Enum):
    PECTORAL = "Pectoral"
    PECTORAL_SUPERIOR = "Pectoral superior"
    DELTOIDES_ANTERIOR = "Deltoides anterior"
    DELTOIDES_LATERAL = "Deltoides lateral"
    DELTOIDES_POSTERIOR = "Deltoides posterior"
    BICEPS = "Biceps"
    TRICEPS = "Triceps"
    DORSALES = "Dorsales"
    TRAPECIO = "Trapecio"
    ROMBOIDES = "Romboides"
    ESPINALES = "Espinales"
    GLUTEO = "Gluteos"
    ISQUIOTIBIALES = "Isquiotibiales"
    CUADRICEPS = "Cuadriceps"
    GEMELOS = "Gemelos"
    ANTEBRAZOS = "Antebrazos"
    ABDOMINALES = "Abdominales"
    ADUCTORES = "Aductores"

    def __str__(self):
        return self.value
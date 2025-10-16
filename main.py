from domain.ejercicio import Ejercicio
from domain.ejercicio_factory import EjercicioFactory
from domain.musculo import Musculo
from domain.rutina import Rutina
from domain.sesion import Sesion
sentadilla = EjercicioFactory.crear("Sentadilla")
press_banco = EjercicioFactory.crear("Press banco")
peso_muerto = EjercicioFactory.crear("Peso muerto")
dominadas = EjercicioFactory.crear("Dominadas")
remo_barra = EjercicioFactory.crear("Remo barra")
press_militar = EjercicioFactory.crear("Press militar")

sesion_1 = Sesion("Piernas")
sesion_1.agregar_series(sentadilla, n_reps=10, n_series=4)
sesion_1.agregar_series(peso_muerto, n_reps=12, n_series=3)

sesion_2 = Sesion("Pull")
sesion_2.agregar_series(remo_barra, n_reps=8, n_series=4)
sesion_2.agregar_series(dominadas, n_reps=10, n_series=3)

sesion_3 = Sesion("Push")
sesion_3.agregar_series(press_banco, n_reps=10, n_series=4)
sesion_3.agregar_series(press_militar, n_reps=12, n_series=3)

rutina_1 = Rutina("LPullPush", id = 1, id_creador = 101, sesiones=[sesion_1, sesion_2, sesion_3])

print(rutina_1)
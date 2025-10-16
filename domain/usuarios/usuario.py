from typing import List
class Usuario:
    def __init__(self, nombre: str, id: int, email: str = None):
        self.nombre = nombre
        self.id = id
        self.email = email

    def agregar_rutina(self, rutina_id: int):
       pass

class Cliente(Usuario):
    def __init__(self, nombre: str, id: int, email: str = None):
        super().__init__(nombre, id, email)
        self.rutinas_creadas = []  # Lista de IDs de rutinas creadas
        self.rutinas_compradas = []  # Lista de IDs de rutinas compradas

    def agregar_rutina(self, rutina_id: int, comprada: bool = False):
        if not comprada:
            self.rutinas_creadas.append(rutina_id)
        else:
            self.rutinas_compradas.append(rutina_id)

class Entrenador(Usuario):
    def __init__(self, nombre: str, id: int, email: str = None):
        super().__init__(nombre, id, email)
        self._clientes = []  # Lista de IDs de clientes
        self._rutinas_creadas = []  # Lista de IDs de rutinas creadas
        self._planes_publicados = []  # Lista de planes de suscripción, FALTA IMPLEMENTAR
        
    
    def agregar_rutina(self, rutina_id: int):
        self._rutinas_creadas.append(rutina_id)
    
    def agregar_cliente(self, cliente_id: int):
        if cliente_id not in self._clientes:
            self._clientes.append(cliente_id)
    
    def eliminar_cliente(self, cliente_id: int):
        if cliente_id in self._clientes:
            self._clientes.remove(cliente_id)

    def _notificar(self, mensaje: str): #REVISAR PATRON OBSERVER
        for cliente_id in self._clientes:
            print(f"Notificación a Cliente {cliente_id}: {mensaje}")

    def publicar_plan(self, plan):
        if plan not in self._planes_publicados:
            self._planes_publicados.append(plan)
            self._notificar(f"{self.nombre} publicó un nuevo plan: {plan.nombre}")

    @property
    def planes(self):
        return self._planes_publicados

    def __repr__(self):
        return f"<Entrenador {self.nombre} ({len(self._seguidores)} seguidores)>"
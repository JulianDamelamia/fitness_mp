# fitness_mp
Proyecto final para Programación 2 -  Marketplace de rutinas de entrenamiento y utilidades para seguimiento

# TO:DO's e ideas de desarrollo

## Lógica y estructura de ejercicios
- hacer clase ejercicio clase oculta

- agregar un decorador que calcule los grupos musculares trabajados por sesión similar
a como se calculaba el costo de una bebida con agregados

- agregar tipos de entrenamiento (fuerza, hipertrofia, etc)

- agregar progresiones (sobrecarga progresiva lineal, doble, ondulante)

- agregar decorador que modifique dificultad según el tipo de progresión elegida

- usar decorador modificador de dificultad para establecer semanas de descarga

## Lógica y estructura de usuarios
- revisar superclase Usuario
- revisar subclases cliente y entrenador
- agregar listener cliente
Usuario
 ├── Entrenador
 │     ├── crea Rutinas propias
 │     ├── publica Planes de Venta
 │     └── notifica a sus Clientes suscritos
 └── Cliente
       ├── compra Rutinas (Planes de Venta)
       └── recibe notificaciones de su Entrenador
- Implementar clase planes_suscripcion: un plan tiene una o más rutinas creadas por un entrenador 
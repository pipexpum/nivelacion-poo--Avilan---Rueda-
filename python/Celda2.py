from Celda1 import Personaje

guerrero = Personaje(
    'Aragorn',
    'Guerrero',
    100,
    18,
    12
)

mago = Personaje(
    'Gandalf',
    'Mago',
    70,
    28,
    5
)

arquero = Personaje(
    'Legolas',
    'Arquero',
    85,
    22,
    8
)

personajes = [
    guerrero,
    mago,
    arquero
]

for p in personajes:
    print(p)

# Modificar uno no afecta a los demas
guerrero.vida -= 30

print(guerrero.vida)  # 70
print(mago.vida)      # 70

# Verificar que son objetos distintos
print(guerrero is mago)  # False

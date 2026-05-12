from python.Celda3 import Personaje


g = Personaje('Aragorn', 'Guerrero', 100, 18, 12)

# Pruebas setNivel
g.nivel = 0   # queda en 1
print(f'Nivel: {g.nivel}')  # 1

g.nivel = 75  # queda en 50
print(f'Nivel: {g.nivel}')  # 50

g.nivel = 10  # queda en 10
print(f'Nivel: {g.nivel}')  # 10

# Pruebas metodos de negocio
g.recibir_dano(25)
g.curar(10)
print(g.esta_vivo())
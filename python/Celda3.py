class Personaje:
    CLASES_VALIDAS = ['Guerrero', 'Mago', 'Arquero']

    def __init__(self, nombre: str, clase: str,
                 vida_max: float, ataque: int, defensa: int):
        self.__nombre     = nombre
        self.__nivel      = 1
        self.__vida_maxima = vida_max
        self.__ataque     = ataque
        self.__defensa    = defensa
        self.__vida       = vida_max
        self.clase        = clase  # usa setter

    # Getters
    @property
    def nombre(self):  return self.__nombre
    @property
    def nivel(self):   return self.__nivel
    @property
    def vida(self):    return self.__vida
    @property
    def ataque(self):  return self.__ataque
    @property
    def defensa(self): return self.__defensa

    # Setter vida con validacion
    @vida.setter
    def vida(self, v):
        if v < 0:                      self.__vida = 0
        elif v > self.__vida_maxima:   self.__vida = self.__vida_maxima
        else:                          self.__vida = v

    # Setter clase con validacion
    @property
    def clase(self): return self.__clase

    @clase.setter
    def clase(self, c):
        if c in self.CLASES_VALIDAS:
            self.__clase = c
        else:
            print(f'Clase invalida: {c}')
            self.__clase = 'Guerrero'

    #  EJERCICIO 2A: Setter nivel con validacion (1 a 50)
    @nivel.setter
    def nivel(self, n):
        if n < 1:       self.__nivel = 1
        elif n > 50:    self.__nivel = 50
        else:           self.__nivel = n

    # Metodos de negocio
    def recibir_dano(self, dano: int):
        dano_real = max(1, dano - self.__defensa)
        self.vida -= dano_real
        print(f'{self.__nombre} recibe {dano_real} de dano. HP:{self.__vida:.0f}')

    def curar(self, cantidad: float):
        self.vida += cantidad
        print(f'{self.__nombre} curado. HP:{self.__vida:.0f}/{self.__vida_maxima:.0f}')

    def esta_vivo(self) -> bool:
        return self.__vida > 0

    def __str__(self):
        return (f'[{self.__clase}] {self.__nombre}'
                f' Nv{self.__nivel}'
                f' | HP:{self.__vida:.0f}/{self.__vida_maxima:.0f}')
    
    
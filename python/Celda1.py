class Personaje:

    def __init__(self, nombre: str,
                 clase: str,
                 vida_max: float,
                 ataque: int,
                 defensa: int):

        self.nombre = nombre
        self.clase = clase
        self.nivel = 1
        self.vida = vida_max
        self.vida_maxima = vida_max
        self.ataque = ataque
        self.defensa = defensa

    def mostrar_estado(self):

        porcentaje = (
            self.vida / self.vida_maxima
        ) * 100

        relleno = int(porcentaje // 10)

        barra = (
            "[" +
            "#" * relleno +
            "." * (10 - relleno) +
            "]"
        )

        if porcentaje <= 0:
            estado = "MUERTO"
        elif porcentaje <= 25:
            estado = "CRITICO"
        elif porcentaje <= 50:
            estado = "HERIDO"
        elif porcentaje <= 75:
            estado = "ESTABLE"
        else:
            estado = "SALUDABLE"

        print(
            f"{barra} "
            f"{porcentaje:.0f}% - "
            f"{estado}"
        )

    def __str__(self):

        return (
            f"[{self.clase}] "
            f"{self.nombre}"
            f" Nv{self.nivel}"
            f" | HP:{self.vida:.0f}"
            f"/{self.vida_maxima:.0f}"
        )


# Prueba
p = Personaje(
    "Legolas",
    "Arquero",
    90,
    20,
    7
)

p.vida = 36

print(p)

p.mostrar_estado()
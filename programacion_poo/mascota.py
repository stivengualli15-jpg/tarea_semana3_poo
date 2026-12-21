class Mascota:
    def __init__(self, nombre: str, especie: str, edad: int) -> None:
        self.nombre = nombre
        self.especie = especie
        self.edad = edad
    def mostrar_informacion(self) -> None:
        """Muestra la información de la mascota en consola."""
        print(f"Nombre : {self.nombre}")
        print(f"Especie: {self.especie}")
        print(f"Edad   : {self.edad} años")
    def hacer_sonido(self) -> None:
        especie_limpia = self.especie.strip().lower()
        if especie_limpia in ("perro", "can"):
            sonido = "¡Guau, guau!"
        elif especie_limpia in ("gato", "felino"):
            sonido = "¡Miau!"
        elif especie_limpia in ("ave", "pájaro", "loro"):
            sonido = "¡Pío, pío!"
        else:
            sonido = "(Sonido característico)"
        print(f"Sonido : {sonido}")
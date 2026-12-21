
from mascota import Mascota
def main() -> None:
    print("=== Gestión de Mascotas (POO) ===\n")
    mascota_1 = Mascota(nombre="Rocky", especie="Perro", edad=3)
    mascota_2 = Mascota(nombre="Misu", especie="Gato", edad=1)

    mascotas = [mascota_1, mascota_2]

    for i, mascota in enumerate(mascotas, start=1):
        print(f"--- Mascota {i} ---")
        mascota.mostrar_informacion()
        mascota.hacer_sonido()
        print()
if __name__ == "__main__":
    main()
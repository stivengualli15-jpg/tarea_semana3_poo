def registrar_mascota() -> dict:
    """Solicita nombre, especie y edad por teclado y los retorna en un diccionario."""
    nombre = input("Ingrese el nombre de la mascota: ").strip()
    especie = input("Ingrese la especie de la mascota (ej. Perro, Gato): ").strip()
    while True:
        entrada_edad = input("Ingrese la edad de la mascota (en años): ").strip()
        try:
            edad = int(entrada_edad)
            if edad < 0:
                print("La edad no puede ser negativa. Intente nuevamente.")
                continue
            break
        except ValueError:
            print("Entrada inválida. Escriba un número entero para la edad.")
    return {
        "nombre": nombre,
        "especie": especie,
        "edad": edad,
    }
def mostrar_informacion(mascota: dict) -> None:
    print("\n=== Información de la Mascota (Programación Tradicional) ===")
    print(f"Nombre : {mascota['nombre']}")
    print(f"Especie: {mascota['especie']}")
    print(f"Edad   : {mascota['edad']} años")
    print("===========================================================")
def main() -> None:
    mascota = registrar_mascota()
    mostrar_informacion(mascota)
if __name__ == "__main__":
    main()
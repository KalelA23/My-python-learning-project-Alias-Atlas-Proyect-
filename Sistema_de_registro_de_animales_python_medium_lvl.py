# Sistema_de_Registro_veterinaria

class Animal:
    def __init__(self, nombre, raza, edad, genero, afecciones):
        self.nombre = nombre
        self.raza = raza
        self.edad = edad
        self.genero = genero
        self.afeccion = afecciones

    def print_info(self):
        print(f"Nombre: {self.nombre}")
        print(f"Raza: {self.raza}")
        print(f"Edad: {self.edad}")
        print(f"Genero: {self.genero}")
        print(f"Afecciones: {self.afeccion}")


vet_animal = dict()

start = int(input(
    "REGISTRO DE VETERINARIA PYTHON\n"
    "1.- Registrar un animal\n"
    "2.- Ver los animales registrados\n"
    "3.- Eliminar a un animal registrado\n"
    "4.- Ver la información de un animal en especifico\n"
    "Seleccione una opcion: "
))

if start == 1:

    nombre = input("Ingrese el nombre: ")
    raza = input("Ingrese la raza: ")
    edad = input("Ingrese la edad: ")
    genero = input("Ingrese el genero: ")
    afeccion = input("Ingrese las afecciones: ")

    animal = Animal(nombre, raza, edad, genero, afeccion)

    vet_animal[nombre] = animal

    print("Animal registrado correctamente.")

elif start == 2:

    if len(vet_animal) == 0:
        print("No hay ningun animal registrado.")

    else:
        for nombre in vet_animal:
            print(nombre)

elif start == 3:

    eliminar = input("Ingrese el nombre del animal que quiere eliminar: ")

    if eliminar in vet_animal:
        del vet_animal[eliminar]
        print("Animal eliminado correctamente.")

    else:
        print("No se encontro ese animal.")

elif start == 4:

    buscar = input("Ingrese el nombre del animal: ")

    if buscar in vet_animal:
        vet_animal[buscar].print_info()

    else:
        print("No se encontro ese animal.")

else:
    print("Opcion no valida.")
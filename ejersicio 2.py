
estudiantes = []

def agregar_estudiante(nombre, nota):
    estudiante = {
        "nombre": nombre,
        "nota": nota
    }
    estudiantes.append(estudiante)

def mostrar_estudiantes():
    for estudiante in estudiantes:
        print("Nombre:", estudiante["nombre"], "- Nota:", estudiante["nota"])

def calcular_promedio():
    if len(estudiantes) == 0:
        return 0
    
    suma = 0
    for estudiante in estudiantes:
        suma += estudiante["nota"]
    
    return suma / len(estudiantes)



cantidad = int(input("¿Cuántos estudiantes desea agregar? "))

for i in range(cantidad):
    nombre = input("Ingrese el nombre del estudiante: ")
    nota = float(input("Ingrese la nota del estudiante: "))
    agregar_estudiante(nombre, nota)

print("\nLista de estudiantes:")
mostrar_estudiantes()

print("Promedio general:", calcular_promedio())

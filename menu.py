from circulo import Circulo
from rectangulo import Rectangulo
from triangulo import Triangulo
from excepciones import ValorGeometricoInvalido
from imprimirFiguras import imprimirFiguras
from totalConjunto import totalConjunto
from filtrar import filtrarData
from eliminarElemento import eliminarElemento

def menu():
    """
    Muestra el menú principal del gestor de figuras geométricas y gestiona la interacción con el usuario.

    Permite al usuario:
    1. Agregar una nueva figura geométrica.
    2. Listar todas las figuras almacenadas.
    3. Calcular y mostrar el total de áreas y perímetros.
    4. Filtrar figuras por tipo.
    5. Eliminar una figura por su índice.
    6. Salir del programa.
    """

    validacion = True
    figuras = []

    while (validacion):
        print("=== Gestor de Figuras Geométricas ===\n1) Agregar figura\n2) Listar figuras\n3) Totales (área y perímetro)\n4) Filtrar por tipo\n5) Eliminar figura por índice\n6) Salir")
        seleccion = int(input("opción: "))

        match(seleccion):
            case 1:
                figuraCreada = crearFigura()

                if figuraCreada.ok:
                    figuras.append(figuraCreada)
                    print("se creo con exito la figura")
                else:
                    print(figuraCreada.mensajeValidacion)
            case 2:
                imprimirFiguras(figuras)
            case 3:
                totalConjunto(figuras)
            case 4:
                seleccionarFiltro(figuras)
            case 5:
                listaConFiguraEliminada = eliminarElemento(figuras)
                figuras = listaConFiguraEliminada
                imprimirFiguras(figuras)
            case 6:
                validacion = False
            case _:
                print("opcion no valida")

def crearFigura():
    """
    Solicita al usuario el tipo de figura a crear y los datos necesarios para construirla.

    Flujo:
        - Si se elige un círculo, se pide el radio.
        - Si se elige un rectángulo, se pide base y altura.
        - Si se elige un triángulo, se piden los tres lados y se valida la desigualdad triangular.

    Retorna:
        Circulo | Rectangulo | Triangulo:
            Instancia de la figura creada.

    Excepciones:
        ValorGeometricoInvalido:
            Si los lados de un triángulo no cumplen la desigualdad triangular.
    """
    print("Agregar figura\na) Círculo\nb) Rectángulo\nc) Triángulo")
    seleccion = input("Elige tipo (a/b/c): ")

    match(seleccion):
            case "a":
                radio = float(input("Ingrese el radio: "))
                circuloCreado = Circulo(radio)
                return circuloCreado
            case "b":
                base = float(input("Ingrese la base: "))
                altura = float(input("Ingrese la altura: "))
                rectanguloCreado = Rectangulo(base, altura)
                return rectanguloCreado
            case "c":
                lado1 = float(input("Ingrese el lado 1: "))
                lado2 = float(input("Ingrese el lado 2: "))
                lado3 = float(input("Ingrese el lado 3: "))
                trianguloCreado = Triangulo(lado1, lado2, lado3)
                try:
                    trianguloCreado.validarDesigualdad()
                except ValorGeometricoInvalido as e:
                    print(f"error: {e}")
                
                return trianguloCreado

def seleccionarFiltro(figuras):
    """
    Permite al usuario filtrar la lista de figuras por tipo.

    Parámetros:
        figuras (list):
            Lista de instancias de figuras geométricas (Círculo, Rectángulo, Triángulo).

    Flujo:
        - El usuario selecciona el tipo de figura a filtrar (a/b/c).
        - Se llama a la función `filtrarData` con el tipo correspondiente.
    """

    print("Filtrar por tipo\na) Círculo\nb) Rectángulo\nc) Triángulo")
    seleccion = input("Elige tipo (a/b/c): ")
    match(seleccion):
        case "a":
            filtrarData(figuras, "Circulo")
        case "b":
            filtrarData(figuras, "Rectangulo")
        case "c":
            filtrarData(figuras, "Triangulo")



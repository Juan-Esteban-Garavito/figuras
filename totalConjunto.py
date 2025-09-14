def totalConjunto(figuras):
    """
    Calcula y muestra los totales de área y perímetro de un conjunto de figuras geométricas.

    Parámetros:
        figuras (list):
            Lista de instancias de figuras geométricas. 
            Cada figura debe implementar los métodos `area()` y `perimetro()`.

    Flujo:
        1. Recorre todas las figuras en la lista.
        2. Acumula el área total y el perímetro total.
        3. Imprime en consola:
            - La cantidad de figuras.
            - El área total.
            - El perímetro total.

    Retorna:
        None
        (La función no devuelve ningún valor; imprime los resultados en consola).

    Ejemplo de salida:
        Totales del conjunto actual:

        Cantidad 3

        Área total: 102.5 

        Perímetro total: 64.3
    """
    sumaArea = 0
    sumaPerimetro = 0

    for figura in figuras:
        sumaArea += figura.area()
        sumaPerimetro += figura.perimetro()
    
    print("Totales del conjunto actual:\n")
    print(f"Cantidad {len(figuras)}\n")
    print(f"Área total: {sumaArea} \n")
    print(f"Perímetro total: {sumaPerimetro} \n")
    
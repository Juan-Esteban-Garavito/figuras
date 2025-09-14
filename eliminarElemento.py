from imprimirFiguras import imprimirFiguras

def eliminarElemento(figuras):
    """
    Elimina una figura de la lista según el índice seleccionado por el usuario.

    Parámetros:
        figuras (list):
            Lista de figuras geométricas previamente creadas.

    Flujo:
        1. Muestra la lista de figuras disponibles mediante la función `imprimirFiguras`.
        2. Solicita al usuario un número que representa la posición de la figura a eliminar.
        3. Si la selección es válida (dentro del rango de la lista), elimina la figura.
        4. Si la selección es inválida, muestra un mensaje de error y no elimina nada.

    Retorna:
        list:
            La lista de figuras actualizada, con la figura eliminada si la selección fue válida.
    """
    imprimirFiguras(figuras)
    seleccion = int(input("Digita el # del elemento a eliminar: "))
    
    if 1 <= seleccion <= len(figuras):
        figuras.pop(seleccion - 1)
    else:
        print("Número inválido")
    
    return figuras

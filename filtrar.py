from imprimirFiguras import imprimirFiguras

def filtrarData(figuras, filtro):
    """
    Filtra una lista de figuras geométricas por tipo y muestra el resultado.

    Parámetros:
        figuras (list):
            Lista de instancias de figuras geométricas (Círculo, Rectángulo, Triángulo, etc.).
        filtro (str):
            Nombre de la clase de la figura a filtrar (ejemplo: "Circulo", "Rectangulo", "Triangulo").

    Flujo:
        - Se recorren todas las figuras y se seleccionan únicamente aquellas cuyo tipo
          coincide con el filtro proporcionado.
        - Las figuras filtradas se muestran mediante la función `imprimirFiguras`.

    Retorna:
        None
        (La función no devuelve nada, solo imprime las figuras filtradas).
    """
    datosFiltrados = list(filter(lambda figura: type(figura).__name__ == filtro, figuras))
    imprimirFiguras(datosFiltrados)
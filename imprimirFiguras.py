def imprimirFiguras(figuras):
    """
    Muestra en consola una tabla con la información de una lista de figuras geométricas.

    Parámetros:
        figuras (list):
            Lista de instancias de figuras geométricas. 
            Cada figura debe implementar los métodos `area()` y `perimetro()`, 
            además de una representación en cadena (`__str__`).

    Formato de salida:
        - Número de la figura (índice en la lista).
        - Tipo de figura (nombre de la clase).
        - Descripción (retorno del método `__str__` de la figura).
        - Área con dos decimales.
        - Perímetro con dos decimales.

    Ejemplo de salida:
        #   Tipo         Descripción                                      Área       Perímetro
        -----------------------------------------------------------------------------------
        1   Circulo      Círculo con radio 5                              78.54      31.42
        2   Rectangulo   Rectángulo base 4, altura 6                      24.00      20.00

    Retorna:
        None
        (La función no devuelve nada; imprime directamente en la consola).
    """

    print(f"{'#':<3} {'Tipo':<12} {'Descripción':<50} {'Área':<10} {'Perímetro':<10}")
    print("-" * 83)
    
    for i, figura in enumerate(figuras, start=1):
        print(f"{i:<3} "
              f"{type(figura).__name__:<12} "
              f"{str(figura):<35} "
              f"{figura.area():<10.2f} "
              f"{figura.perimetro():<10.2f}")

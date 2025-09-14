from excepciones import ValorGeometricoInvalido

class FiguraGeometrica:
    """
    Clase base para la creación de figuras geométricas.

    Esta clase define atributos y validaciones comunes que serán heredados
    por figuras específicas como Círculo, Rectángulo o Triángulo.

    """
    def __init__(self, lados):
        self.__lados = lados
        self.__mensajeValidacion = ""
        self.__ok = True

    @property
    def lados(self):
        """Obtiene la lista de lados de la figura."""
        return self.__lados

    @lados.setter
    def lados(self, numeroLados):
        """Asigna una nueva lista de lados a la figura."""
        self.__lados = numeroLados

    @property
    def mensajeValidacion(self):
        """Devuelve el mensaje de validación de la figura."""
        return self.__mensajeValidacion

    @mensajeValidacion.setter
    def mensajeValidacion(self, mensaje):
        """
        Asigna un mensaje de validación y marca la figura como inválida.

        Parámetros:
            mensaje (str): Texto que describe el error de validación.
        """
        self.__ok = False
        self.__mensajeValidacion = mensaje

    @property
    def ok(self):
        """Indica si la figura pasó las validaciones (True/False)."""
        return self.__ok
    
    def validarMedidaLado(self, lados):
        """
        Valida que todos los lados de la figura sean mayores a 0.

        Parámetros:
            lados (list[float]): Lista de longitudes a validar.

        Excepciones:
            ValorGeometricoInvalido:
                Si algún lado es menor o igual a 0, se lanza esta excepción
                y se asigna un mensaje de validación.
        """
        for lado in lados:
            if lado < 0:
                self.mensajeValidacion = "Longitud no valida, debe de ser mayor a 0, la figura no se guardara"
                raise ValorGeometricoInvalido(self.mensajeValidacion)
import math
from figuraGeometrica import FiguraGeometrica
from excepciones import ValorGeometricoInvalido

class Triangulo(FiguraGeometrica):
    """
    Representa un triángulo definido por tres lados.

    Hereda de:
        FiguraGeometrica

    Atributos privados:
        __l1 (float): Longitud del lado 1.
        __l2 (float): Longitud del lado 2.
        __l3 (float): Longitud del lado 3.

    Propiedades:
        lado1 (float): Devuelve o asigna la longitud del lado 1.
        lado2 (float): Devuelve o asigna la longitud del lado 2.
        lado3 (float): Devuelve o asigna la longitud del lado 3.

    Métodos:
        perimetro() -> float:
            Calcula y devuelve el perímetro del triángulo.
        area() -> float:
            Calcula y devuelve el área del triángulo usando la fórmula de Herón.
        validarDesigualdad() -> None:
            Verifica si los lados cumplen con la desigualdad triangular.
            Lanza una excepción `ValorGeometricoInvalido` en caso de incumplimiento.
        __str__() -> str:
            Retorna una representación en cadena del triángulo con sus lados.

    Excepciones:
        ValorGeometricoInvalido:
            - Si algún lado es menor o igual a 0 (validador heredado).
            - Si no se cumple la desigualdad triangular.
    """

    
    def __init__(self, lado1, lado2, lado3):
        """
        Inicializa un triángulo con tres lados.

        Parámetros:
            lado1 (float): Longitud del primer lado.
            lado2 (float): Longitud del segundo lado.
            lado3 (float): Longitud del tercer lado.
        """
        self.__l1 = float(lado1)
        self.__l2 = float(lado2)
        self.__l3 = float(lado3)

        try:
            self.validarMedidaLado([lado1, lado2, lado3])
        except ValorGeometricoInvalido as e:
            print(f"error: {e}")
        super().__init__(lados=3)

    @property
    def lado1(self):
        """Devuelve la longitud del lado 1."""
        return self.__l1

    @lado1.setter
    def lado1(self, v):
        """Asigna un nuevo valor al lado 1."""
        self.__l1 = v

    @property
    def lado2(self):
        """Devuelve la longitud del lado 2."""
        return self.__l2

    @lado2.setter
    def lado2(self, v):
        """Asigna un nuevo valor al lado 2."""
        self.__l2 = v

    @property
    def lado3(self):
        """Devuelve la longitud del lado 3."""
        return self.__l3

    @lado3.setter
    def lado3(self, v):
        """Asigna un nuevo valor al lado 3."""
        self.__l3 = v

    def perimetro(self):
        """Calcula y retorna el perímetro del triángulo."""
        return self.__l1 + self.__l2 + self.__l3
    
    def area(self):
        """
        Calcula y retorna el área del triángulo usando la fórmula de Herón.

        Fórmula:
            s = (lado1 + lado2 + lado3) / 2
            área = √(s * (s - lado1) * (s - lado2) * (s - lado3))
        """
        s = self.perimetro() / 2.0
        return math.sqrt(s * (s - self.__l1) * (s - self.__l2) * (s - self.__l3))
    
    def validarDesigualdad(self):
        """
        Verifica que los lados cumplan con la desigualdad triangular.

        Condiciones:
            - lado1 + lado2 > lado3
            - lado1 + lado3 > lado2
            - lado2 + lado3 > lado1

        Excepciones:
            ValorGeometricoInvalido:
                Si no se cumple alguna de las condiciones, se lanza la excepción
                y se asigna un mensaje de validación.
        """
        if not (self.__l1 + self.__l2 > self.__l3 and
                self.__l1 + self.__l3 > self.__l2 and
                self.__l2 + self.__l3 > self.__l1):
            self.mensajeValidacion = "No cumple con la desigualdad triangular."
            raise ValorGeometricoInvalido(self.mensajeValidacion)
        
    def __str__(self) -> str:
        """Devuelve una representación en cadena del triángulo."""
        return f"Triangulo(Lado 1={self.lado1}, Lado 2={self.lado2}, Lado 3={self.lado3})"

from figuraGeometrica import FiguraGeometrica
from excepciones import ValorGeometricoInvalido

class Rectangulo(FiguraGeometrica):
    """
    Representa un rectángulo dentro del sistema de figuras geométricas.

    Hereda de:
        FiguraGeometrica

    Atributos privados:
        __base (float):
            Longitud de la base del rectángulo.
        __altura (float):
            Longitud de la altura del rectángulo.

    Propiedades:
        base (float):
            Obtiene o asigna la base del rectángulo.
        altura (float):
            Obtiene o asigna la altura del rectángulo.

    Métodos:
        area() -> float:
            Calcula y retorna el área del rectángulo.
        perimetro() -> float:
            Calcula y retorna el perímetro del rectángulo.
        __str__() -> str:
            Devuelve una representación en cadena del rectángulo en el formato:
            "Rectangulo(base=<valor>, altura=<valor>)"

    Validaciones:
        - En el constructor, se valida que la base y la altura sean mayores que 0.
        - Si la validación falla, se lanza una excepción `ValorGeometricoInvalido`.

    Ejemplo:
        >>> r = Rectangulo(4, 6)
        >>> r.area()
        24.0
        >>> r.perimetro()
        20.0
        >>> print(r)
        Rectangulo(base=4.0, altura=6.0)
    """
    def __init__(self, base: float, altura: float):
        super().__init__(lados=4)      
        
        self.__base = base
        self.__altura = altura
        
        try:
            self.validarMedidaLado([base, altura])
        except ValorGeometricoInvalido as e:
            print(f"error: {e}")                

    @property
    def base(self) -> float:
        return self.__base

    @base.setter
    def base(self, valor):
        self.__base = float(valor)

    @property
    def altura(self) -> float:
        return self.__altura

    @altura.setter
    def altura(self, valor):
        self._altura = float(valor)

    def area(self) -> float:
        return self.base * self.altura

    def perimetro(self) -> float:
        return 2 * (self.base * self.altura)

    def __str__(self) -> str:
        return f"Rectangulo(base={self.base}, altura={self.altura})"
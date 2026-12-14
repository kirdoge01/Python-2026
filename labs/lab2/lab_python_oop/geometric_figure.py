from abc import ABC, abstractmethod
from math import isfinite

class GeometricFigure(ABC):
    name = "Фигура"

    @abstractmethod
    def area(self):
        """Вычислить площадь."""

    @classmethod
    def figure_name(cls):
        return cls.name

    @staticmethod
    def positive(value):
        if not isfinite(value) or value <= 0:
            raise ValueError("Размер должен быть конечным и положительным")
        return value

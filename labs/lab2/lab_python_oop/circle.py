from math import pi
from .figure_color import FigureColor
from .geometric_figure import GeometricFigure

class Circle(GeometricFigure):
    name = "Круг"

    def __init__(self, radius, color):
        self.radius = self.positive(radius)
        self.color = FigureColor(color)

    def area(self):
        return pi * self.radius**2

    def __repr__(self):
        return "{}: радиус {:g}, цвет {}, площадь {:.4f}".format(
            self.figure_name(), self.radius, self.color.value, self.area())

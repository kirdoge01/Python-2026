from .figure_color import FigureColor
from .geometric_figure import GeometricFigure

class Rectangle(GeometricFigure):
    name = "Прямоугольник"

    def __init__(self, width, height, color):
        self.width = self.positive(width)
        self.height = self.positive(height)
        self.color = FigureColor(color)

    def area(self):
        return self.width * self.height

    def __repr__(self):
        return "{}: {:g} × {:g}, цвет {}, площадь {:.4f}".format(
            self.figure_name(), self.width, self.height, self.color.value, self.area())

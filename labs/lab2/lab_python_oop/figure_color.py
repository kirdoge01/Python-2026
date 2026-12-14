class FigureColor:
    def __init__(self, value):
        self.value = value

    @property
    def value(self):
        return self._value

    @value.setter
    def value(self, new_value):
        if not isinstance(new_value, str) or not new_value.strip():
            raise ValueError("Цвет должен быть непустой строкой")
        self._value = new_value.strip()

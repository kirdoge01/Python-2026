class Unique:
    """Убирает повторы, сохраняя исходный порядок и первое написание."""
    def __init__(self, items, **kwargs):
        self.items = iter(items)
        self.ignore_case = kwargs.get("ignore_case", False)
        self.seen = set()

    def __iter__(self):
        return self

    def __next__(self):
        for item in self.items:
            label = item.casefold() if self.ignore_case and isinstance(item, str) else item
            if label not in self.seen:
                self.seen.add(label)
                return item
        raise StopIteration

if __name__ == "__main__":
    labels = ["Альфа", "АЛЬФА", "бета", "Бета", "Альфа"]
    print("Обычный режим:", list(Unique(labels)))
    print("Без учёта регистра:", list(Unique(iter(labels), ignore_case=True)))

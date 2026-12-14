def field(items, *keys):
    """Получать выбранные значения по одному, исключая None."""
    if not keys:
        raise ValueError("Укажите хотя бы один ключ")
    for item in items:
        selected = {key: item[key] for key in keys if item.get(key) is not None}
        if selected:
            yield selected[keys[0]] if len(keys) == 1 else selected

if __name__ == "__main__":
    records = [{"name": "Монитор", "count": 0}, {"name": "Кабель"}, {"name": None}]
    print("Один ключ:", list(field(records, "name")))
    print("Два ключа:", list(field(records, "name", "count")))

"""ПиКЯП: РК-1, запросы Д, предметная область № 33."""
from dataclasses import dataclass
from operator import itemgetter


@dataclass(frozen=True)
class DataTable:
    id: int
    name: str


@dataclass(frozen=True)
class DataRow:
    id: int
    label: str  # Значение текстового поля строки: фамилия клиента.
    amount: int  # Сумма заявки в рублях.
    table_id: int  # Внешний ключ основной таблицы (1:М).


@dataclass(frozen=True)
class TableRowLink:
    table_id: int
    row_id: int


TABLES = (
    DataTable(1, "Активные заявки"),
    DataTable(2, "Архив заявок"),
    DataTable(3, "Обработанные заявки"),
)
ROWS = (
    DataRow(101, "Смирнов", 12000, 1),
    DataRow(102, "Кузнецова", 18000, 1),
    DataRow(103, "Орлов", 8000, 2),
    DataRow(104, "Соколова", 10000, 2),
    DataRow(105, "Волков", 20000, 3),
)
LINKS = (
    TableRowLink(1, 101),
    TableRowLink(1, 102),
    TableRowLink(2, 101),
    TableRowLink(2, 103),
    TableRowLink(3, 104),
)


def d1(rows, tables):
    """Фамилии на «ов» и их основные таблицы по внешнему ключу."""
    names = {table.id: table.name for table in tables}
    return [
        (row.label, names[row.table_id])
        for row in rows
        if row.label.casefold().endswith("ов")
    ]


def d2(rows, tables):
    """Таблицы со средними суммами по возрастанию."""
    grouped = {table.id: [] for table in tables}
    for row in rows:
        grouped[row.table_id].append(row.amount)
    result = [
        (table.name, sum(grouped[table.id]) / len(grouped[table.id]))
        for table in tables
        if grouped[table.id]
    ]
    return sorted(result, key=itemgetter(1))


def d3(rows, tables, links):
    """Таблицы на «А» и строки, связанные через промежуточный класс."""
    rows_by_id = {row.id: row for row in rows}
    return {
        table.name: [
            rows_by_id[link.row_id].label
            for link in links
            if link.table_id == table.id
        ]
        for table in tables
        if table.name.casefold().startswith("а")
    }


def main():
    print("Д1. Строки с фамилией на «ов» и их основные таблицы")
    for label, name in d1(ROWS, TABLES):
        print(f"  {label} — {name}")

    print("\nД2. Средняя сумма заявки по таблицам, руб.")
    for name, average in d2(ROWS, TABLES):
        print(f"  {name} — {average:.2f}")

    print("\nД3. Таблицы на «А» и связанные строки")
    for name, labels in d3(ROWS, TABLES, LINKS).items():
        print(f"  {name} — {', '.join(labels) if labels else 'нет строк'}")


if __name__ == "__main__":
    main()

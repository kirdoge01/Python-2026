import unittest

from main import DataRow, DataTable, LINKS, ROWS, TABLES, d1, d2, d3


class QueryTests(unittest.TestCase):
    def test_links_reference_existing_keys(self):
        tables = {table.id for table in TABLES}
        rows = {row.id for row in ROWS}
        self.assertEqual(len(tables), len(TABLES))
        self.assertEqual(len(rows), len(ROWS))
        self.assertEqual(len(set(LINKS)), len(LINKS))
        self.assertTrue(all(row.table_id in tables for row in ROWS))
        self.assertTrue(all(link.table_id in tables and link.row_id in rows
                            for link in LINKS))

    def test_d1_filters_suffix_and_keeps_primary_table(self):
        self.assertEqual(d1(ROWS, TABLES), [
            ("Смирнов", "Активные заявки"),
            ("Орлов", "Архив заявок"),
            ("Волков", "Обработанные заявки"),
        ])

    def test_d2_average_sorting_and_empty_table(self):
        self.assertEqual(d2(ROWS, TABLES + (DataTable(4, "Пустая"),)), [
            ("Архив заявок", 9000.0),
            ("Активные заявки", 15000.0),
            ("Обработанные заявки", 20000.0),
        ])

    def test_d3_same_row_can_belong_to_two_tables(self):
        self.assertEqual(d3(ROWS, TABLES, LINKS), {
            "Активные заявки": ["Смирнов", "Кузнецова"],
            "Архив заявок": ["Смирнов", "Орлов"],
        })

    def test_cyrillic_a_does_not_match_latin_a(self):
        self.assertEqual(d3(ROWS, TABLES + (DataTable(4, "Archive"),), LINKS),
                         d3(ROWS, TABLES, LINKS))

    def test_d1_is_case_insensitive(self):
        self.assertEqual(d1((DataRow(200, "ПЕТРОВ", 10, 1),), TABLES),
                         [("ПЕТРОВ", "Активные заявки")])


if __name__ == "__main__":
    unittest.main()

import unittest
import json
import os
import To_Do_List


class TestTodo(unittest.TestCase):

    def setUp(self):
        """Создаём тестовый файл перед каждым тестом."""
        self.tasks = [
            {"title": "Задача 1", "status": "не готово"},
            {"title": "Задача 2", "status": "готово"}
        ]
        with open("tasks.json", "w", encoding="utf-8") as f:
            json.dump(self.tasks, f, ensure_ascii=False)

    def tearDown(self):
        """Удаляем файл после теста."""
        if os.path.exists("tasks.json"):
            os.remove("tasks.json")

    def test_load(self):
        """Загрузка задач из файла."""
        loaded = To_Do_List.load_tasks()
        self.assertEqual(len(loaded), 2)

    def test_save(self):
        """Сохранение задач в файл."""
        To_Do_List.save_tasks(self.tasks)
        with open("tasks.json", "r", encoding="utf-8") as f:
            saved = json.load(f)
        self.assertEqual(len(saved), 2)

    def test_add(self):
        """Добавление новой задачи (эмулируем ввод)."""
        import builtins
        old = builtins.input
        builtins.input = lambda _: "Новая"
        try:
            To_Do_List.add_task(self.tasks)
        finally:
            builtins.input = old

        self.assertEqual(len(self.tasks), 3)
        self.assertEqual(self.tasks[-1]["status"], "не готово")


if __name__ == "__main__":
    unittest.main()
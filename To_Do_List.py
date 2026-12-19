import json
import logging

FILE = "tasks.json"
LOG_FILE = "errors.log"

# Настройка логирования ошибок в файл
logging.basicConfig(filename=LOG_FILE, level=logging.ERROR, format="%(asctime)s - %(levelname)s - %(message)s")

def load_tasks():
    try:
        with open(FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError as e:
        logging.error(f"Ошибка при загрузке задач: {e}")
        return []

def save_tasks(tasks):
    try:
        with open(FILE, "w", encoding="utf-8") as f:
            json.dump(tasks, f, ensure_ascii=False, indent=4)
    except Exception as e:
        logging.error(f"Ошибка при сохранении задач: {e}")
        print("Произошла ошибка при сохранении задач")

def show_tasks(tasks):
    print("\n--- СПИСОК ЗАДАЧ ---")
    found = False
    for i in range(len(tasks)):
        task = tasks[i]
        if mode == "done" and task["status"] == "готово":
            continue
        if mode == "indone" and task["status"] == "не готово":
            continue
        print(i + 1, task["title"], "-", task["status"])
        found = True
    if not found:
        print("Задачи не найдены")

def add_task(tasks):
    title = input("Введите название задачи: ")
    tasks.append({"title": title, "status": "не готово"})
    save_tasks(tasks)
    print("Задача добавлена!")

def toggle_task(tasks):
    show_tasks(tasks)
    if len(tasks) == 0:
        return
    try:
        num = int(input("Введите номер задачи: "))
    except ValueError:
        logging.error("Ошибка: введено не число при выборе задачи")
        print("Ошибка: введите число")
        return
    index = num - 1
    if 0 <= index < len(tasks):
        if tasks[index]["status"] == "не готово":
            tasks[index]["status"] = "готово"
        else:
            tasks[index]["status"] = "не готово"
        save_tasks(tasks)
        print("Статус изменен!")

    
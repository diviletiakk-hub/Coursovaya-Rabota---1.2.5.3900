import json
import logging

FILE = "tasks.json" # файл для хранения задач
LOG_FILE = "errors.log" # логирование ошибок в файл

# Настройка логирования ошибок в файл
logging.basicConfig(filename=LOG_FILE, level=logging.ERROR, format="%(asctime)s - %(levelname)s - %(message)s")

def load_tasks(): # реализация загрузки задач с обработкой ошибок
    try:
        with open(FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError as e:
        logging.error(f"Ошибка при загрузке задач: {e}")
        return []

def save_tasks(tasks): # реализация сохранения задач с обработкой ошибок
    try:
        with open(FILE, "w", encoding="utf-8") as f:
            json.dump(tasks, f, ensure_ascii=False, indent=4)
    except Exception as e:
        logging.error(f"Ошибка при сохранении задач: {e}")
        print("Произошла ошибка при сохранении задач")

def show_tasks(tasks, mode="all"): # реализация показа задач с фильтрацией по статусу
    print("\n--- СПИСОК ЗАДАЧ ---")
    found = False
    for i in range(len(tasks)):
        task = tasks[i]
        if mode == "done" and task["status"] != "готово":
            continue
        if mode == "undone" and task["status"] != "не готово":
            continue
        print(i + 1, task["title"], "-", task["status"])
        found = True
    if not found:
        print("Задач нет")

def add_task(tasks): # реализация добавления задачи
    title = input("Введите название задачи: ")
    tasks.append({"title": title, "status": "не готово"})
    save_tasks(tasks)
    print("Задача добавлена!")

def toggle_task(tasks): # реализация изменения статуса задачи с проверкой на корректность ввода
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

def delete_task(tasks): # реализация удаления задачи с проверкой на корректность ввода
    show_tasks(tasks)
    if len(tasks) == 0:
        return
    try:
        num = int(input("Введите номер задачи для удаления: "))
    except ValueError:
        logging.error("Некорректный ввод при удалении задачи")
        print("Ошибка: Введите число")
        return
    index = num - 1
    if 0 <= index < len(tasks):
        tasks.pop(index)
        save_tasks(tasks)
        print("Задача удалена!")   
    else:
        print("Такой задачи нет")

def main(): # сборка всех функций в одну программу с обработкой ошибок
    tasks = load_tasks()
    
    while True:
        print("\n=== ЗАДАЧНИК ===")
        print("1. Показать все задачи")
        print("2. Добавить задачу")
        print("3. Изменить статус задачи")
        print("4. Удалить задачу")
        print("5. Показать выполненные")
        print("6. Показать невыполненные")
        print("0. Выход")
        
        choice = input("Выберите пункт: ")
        
        if choice == "1":
            show_tasks(tasks, "all")
        elif choice == "2":
            add_task(tasks)
        elif choice == "3":
            toggle_task(tasks)
        elif choice == "4":
            delete_task(tasks)
        elif choice == "5":
            show_tasks(tasks, "done")
        elif choice == "6":
            show_tasks(tasks, "undone")
        elif choice == "0":
            print("Выход")
            break
        else:
            print("Неверный ввод")
if __name__ == "__main__":
    main()
    
import json

FILE = "tasks.json"

try:
    with open(FILE, "r", encoding="utf-8") as f:
        tasks = json.load(f)
except:
    tasks = []

while True: # меню
    print("\n=== ЗАДАЧНИК ===")
    print("1. Показать все задачи")
    print("2. Добавить задачу")
    print("3. Изменить статус задачи")
    print("4. Удалить задачу")
    print("5. Показать выполненные")
    print("6. Показать невыполненные")
    print("0. Выход")

    choice = input("Выберите пункт: ")
    
    if choice == "1": # меню
        print("\n--- СПИСОК ЗАДАЧ ---")
        if len(tasks) == 0:
            print("Задач нет.")
        else:
            for i in range(len(tasks)):
                print(i + 1, tasks[i]["title"], "-", tasks[i]["status"])
    
    
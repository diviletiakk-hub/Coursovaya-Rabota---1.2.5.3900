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
    
    elif choice == "2": # добавление задачи
        title = input("Введите название задачи: ")
        tasks.append({"title": title, "status": "не готово"})
        with open(FILE, "w", encoding="utf-8") as f:
            json.dump(tasks, f, ensure_ascii=False, indent=4)
        print("Задача добавлена!")

    elif choice == "3": # изменение статуса
        print("\n--- СПИСОК ЗАДАЧ ---")
        for i in range(len(tasks)):
            print(i + 1, tasks[i]["title"], "-", tasks[i]["status"])
        if len(tasks) > 0: # есть ли задачи?
            num = int(input("Введите номер задачи для изменения статуса: "))
            index = num - 1
            if 0 <= index < len(tasks): # выбор задачи от 1 до номера посленей добавленой задачи
                if tasks[index]["status"] == "не готово":
                    tasks[index]["status"] = "готово"
                else:
                    tasks[index]["status"] = "не готово"
                with open(FILE, "w", encoding="utf-8") as f:
                    json.dump(tasks, f, ensure_ascii=False)
                print("Статус изменен!")
            else: # если нет такой задачи
                print("Такой задачи нет")

    elif choice == "4": # возможность удаления задачи
            print("\n--- СПИСОК ЗАДАЧ ---")
            for i in range(len(tasks)):
                print(i + 1, tasks[i]["title"], "-", tasks[i]["status"])
            if len(tasks) > 0:
                num = int(input("Введите номер задачи, чтобы удалить: "))
                index = num - 1
                if 0 <= index < len(tasks): # выбор задачи от 1 до последнего номера добавленой задачи
                    del tasks[index] # удаление задачи
                    with open(FILE, "w", encoding="utf-8") as f:
                        json.dump(tasks, f, ensure_ascii=False)
                    print("Задача удалена!")
                else:
                    print("Такой задачи нет")

    elif choice == "5": # возможноть посмотреть выполненные задачи
        print("\n--- ВЫПОЛНЕННЫЕ ЗАДАЧИ ---")
        found = False
        for i in range(len(tasks)):
            if tasks[i]["status"] == "готово":
                print(i + 1, tasks[i]["title"], "-", tasks[i]["status"])
                found = True
        if not found:
            print("Выполненных задач нет")

    elif choice == "6": # возможность посмотреть невыполненные задачи
        print("\n--- НЕВЫПОЛНЕННЫЕ ЗАДАЧИ ---")
        found = False
        for i in range(len(tasks)):
            if tasks[i]["status"] == "не готово":
                print(i + 1, tasks[i]["title"], "-", tasks[i]["status"])
                found = True
        if not found:
            print("Невыполненных задач нет")

    elif choice == "0": # выход из программы, программа заканчивает работу
        print("Выход из программы")
        break
    else: # если выбраны номера не данные в меню или буквы и другие символы, то выведет ошибку
        print("Некорректный ввод, попробуйте снова")

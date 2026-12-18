"""
todo-app — простое консольное приложение для управления задачами.
"""


def add_task(tasks, text):
    tasks.append({"text": text, "done": False})
    return tasks


def list_tasks(tasks):
    if not tasks:
        print("Список задач пуст.")
        return
    for i, t in enumerate(tasks, start=1):
        mark = "✓" if t["done"] else " "
        print(f"{i}. [{mark}] {t['text']}")
    return tasks


def main():
    tasks = []
    add_task(tasks, "Купить молоко")
    add_task(tasks, "Сделать лабу")
    list_tasks(tasks)


if __name__ == "__main__":
    main()
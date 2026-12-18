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


def mark_done(tasks, index):
    """Отмечает задачу по 1-based индексу как выполненную."""
    if 1 <= index <= len(tasks):
        tasks[index - 1]["done"] = True
    else:
        print(f"Задачи с номером {index} нет.")
    return tasks


def main():
    tasks = []
    add_task(tasks, "Купить молоко")
    add_task(tasks, "Сделать лабу")
    mark_done(tasks, 1)
    list_tasks(tasks)


if __name__ == "__main__":
    main()
"""
todo-app — простое консольное приложение для управления задачами.
"""


def add_task(tasks, text):
    tasks.append({"text": text, "done": False})
    return tasks


def main():
    tasks = []
    add_task(tasks, "Купить молоко")
    print("TODO app v0.1:", tasks)


if __name__ == "__main__":
    main()
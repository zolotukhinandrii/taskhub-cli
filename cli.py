import argparse

import taskhub


def main():
    parser = argparse.ArgumentParser(description="TaskHub CLI — список завдань")
    commands = parser.add_subparsers(dest="command", required=True)

    add = commands.add_parser("add", help="додати завдання")
    add.add_argument("text", nargs="+", help="текст завдання")

    commands.add_parser("show", help="показати всі завдання")

    edit = commands.add_parser("edit", help="змінити завдання")
    edit.add_argument("number", type=int, help="номер завдання")
    edit.add_argument("text", nargs="+", help="новий текст")

    complete = commands.add_parser("complete", help="позначити завдання виконаним (видалити)")
    complete.add_argument("number", type=int, help="номер завдання")

    commands.add_parser("clear", help="видалити всі завдання")

    args = parser.parse_args()
    tasks = taskhub.load_tasks()

    try:
        if args.command == "add":
            taskhub.add_task(tasks, " ".join(args.text))
            print("Завдання додано")
        elif args.command == "show":
            if not tasks:
                print("Список завдань порожній")
            for number, task in enumerate(tasks, start=1):
                print(f"{number}. {task}")
        elif args.command == "edit":
            taskhub.edit_task(tasks, args.number, " ".join(args.text))
            print("Завдання змінено")
        elif args.command == "complete":
            done = taskhub.complete_task(tasks, args.number)
            print(f"Виконано: {done}")
        elif args.command == "clear":
            taskhub.clear_tasks(tasks)
            print("Список очищено")
    except ValueError as error:
        print(f"Помилка: {error}")


if __name__ == "__main__":
    main()

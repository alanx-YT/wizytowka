
import json
import os
from datetime import datetime

FILE = "tasks.json"


def load_tasks():
    if os.path.exists(FILE):
        with open(FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    return []


def save_tasks():
    with open(FILE, "w", encoding="utf-8") as file:
        json.dump(tasks, file, indent=4, ensure_ascii=False)


def add_task():
    name = input("\nNazwa zadania: ").strip()

    if not name:
        print("Nazwa nie może być pusta!")
        return

    priority = input("Priorytet (niski/średni/wysoki): ").lower()

    if priority not in ["niski", "średni", "wysoki"]:
        priority = "średni"

    tasks.append({
        "id": max([t["id"] for t in tasks], default=0) + 1,
        "name": name,
        "priority": priority,
        "done": False,
        "date": datetime.now().strftime("%Y-%m-%d %H:%M")
    })

    save_tasks()
    print("Dodano zadanie!")


def show_tasks():
    print("\n========== TWOJE ZADANIA ==========")

    if not tasks:
        print("Brak zadań.")
        return

    for task in tasks:
        status = "✓" if task["done"] else " "
        print(
            f"[{status}] ID: {task['id']} | "
            f"{task['name']} | {task['priority']}"
        )


def complete_task():
    show_tasks()

    try:
        task_id = int(input("\nID zadania do ukończenia: "))
    except ValueError:
        print("Podaj poprawne ID!")
        return

    for task in tasks:
        if task["id"] == task_id:
            task["done"] = True
            save_tasks()
            print("Zadanie ukończone!")
            return

    print("Nie znaleziono zadania.")


def delete_task():
    show_tasks()

    try:
        task_id = int(input("\nID zadania do usunięcia: "))
    except ValueError:
        print("Niepoprawne ID!")
        return

    global tasks
    new_tasks = [t for t in tasks if t["id"] != task_id]

    if len(new_tasks) == len(tasks):
        print("Nie znaleziono zadania.")
        return

    tasks = new_tasks
    save_tasks()
    print("Usunięto zadanie!")


def statistics():
    total = len(tasks)
    done = sum(1 for t in tasks if t["done"])
    pending = total - done

    print("\n========== STATYSTYKI ==========")
    print(f"Wszystkie zadania: {total}")
    print(f"Ukończone: {done}")
    print(f"Pozostałe: {pending}")

    if total:
        print(f"Postęp: {done / total * 100:.1f}%")


def search_tasks():
    query = input("\nSzukaj: ").lower()

    results = [t for t in tasks if query in t["name"].lower()]

    for task in results:
        print(f"ID {task['id']}: {task['name']}")

    if not results:
        print("Brak wyników.")


tasks = load_tasks()


def main():
    while True:
        print("""
╔════════════════════════════╗
║       CYBERTASK v1.0       ║
╠════════════════════════════╣
║ 1. Dodaj zadanie           ║
║ 2. Pokaż zadania           ║
║ 3. Ukończ zadanie          ║
║ 4. Usuń zadanie            ║
║ 5. Statystyki              ║
║ 6. Wyszukaj zadanie        ║
║ 0. Wyjdź                   ║
╚════════════════════════════╝
""")

        choice = input("Wybierz opcję: ")

        if choice == "1":
            add_task()
        elif choice == "2":
            show_tasks()
        elif choice == "3":
            complete_task()
        elif choice == "4":
            delete_task()
        elif choice == "5":
            statistics()
        elif choice == "6":
            search_tasks()
        elif choice == "0":
            print("Do zobaczenia!")
            break
        else:
            print("Nieznana opcja!")


if __name__ == "__main__":
    main()

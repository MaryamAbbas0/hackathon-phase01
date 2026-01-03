tasks = []

def show_tasks():
    if not tasks:
        print("No tasks available.")
        return
    for i, task in enumerate(tasks):
        status = "✅" if task["completed"] else "❌"
        print(f"{i}. {task['title']} - {task['description']} [{status}]")

def add_task():
    title = input("Enter task title: ")
    description = input("Enter task description: ")
    tasks.append({"title": title, "description": description, "completed": False})
    print("Task added!")

def update_task():
    show_tasks()
    idx = int(input("Enter task number to update: "))
    if 0 <= idx < len(tasks):
        tasks[idx]["title"] = input("New title: ")
        tasks[idx]["description"] = input("New description: ")
        print("Task updated!")
    else:
        print("Invalid task number.")

def delete_task():
    show_tasks()
    idx = int(input("Enter task number to delete: "))
    if 0 <= idx < len(tasks):
        tasks.pop(idx)
        print("Task deleted!")
    else:
        print("Invalid task number.")

def toggle_task():
    show_tasks()
    idx = int(input("Enter task number to toggle: "))
    if 0 <= idx < len(tasks):
        tasks[idx]["completed"] = not tasks[idx]["completed"]
        print("Task status toggled!")
    else:
        print("Invalid task number.")

def main():
    while True:
        print("\nCommands: show, add, update, delete, toggle, exit")
        cmd = input("Enter command: ").strip().lower()
        if cmd == "show":
            show_tasks()
        elif cmd == "add":
            add_task()
        elif cmd == "update":
            update_task()
        elif cmd == "delete":
            delete_task()
        elif cmd == "toggle":
            toggle_task()
        elif cmd == "exit":
            break
        else:
            print("Invalid command.")

if __name__ == "__main__":
    main()

def show_tasks():
    try:
        with open("tasks.txt", "r") as file:
            tasks = file.readlines()

            if not tasks:
                print("\nNo tasks found.\n")
            else:
                print("\nYour Tasks:")
                for index, task in enumerate(tasks, start=1):
                    print(f"{index}. {task.strip()}")

    except FileNotFoundError:
        print("\nNo task file found.\n")


def add_task():
    task = input("Enter new task: ")

    with open("tasks.txt", "a") as file:
        file.write(task + "\n")

    print("Task added successfully!\n")


def remove_task():
    show_tasks()

    try:
        task_number = int(input("\nEnter task number to remove: "))

        with open("tasks.txt", "r") as file:
            tasks = file.readlines()

        if 1 <= task_number <= len(tasks):
            removed = tasks.pop(task_number - 1)

            with open("tasks.txt", "w") as file:
                file.writelines(tasks)

            print(f"Removed task: {removed}")

        else:
            print("Invalid task number.")

    except ValueError:
        print("Please enter a valid number.")

def show_statistics():
    try:
        with open("tasks.txt", "r") as file:
            tasks = file.readlines()

        tasks = [t.strip() for t in tasks if t.strip()]

        total_tasks = len(tasks)
        completed = sum(1 for t in tasks if "[DONE]" in t)
        pending = total_tasks - completed

        print("\n===== TASK STATISTICS =====")
        print(f"Total Tasks  : {total_tasks}")
        print(f"Completed    : {completed}")
        print(f"Pending      : {pending}")
        if total_tasks > 0:
            percent = (completed / total_tasks) * 100
            print(f"Progress     : {percent:.1f}%")
        print("============================")

    except FileNotFoundError:
        print("\nNo task file found. Add some tasks first!")


while True:
    print("\n===== TO-DO LIST MENU =====")
    print("1. View Tasks")
    print("2. Add Task")
    print("3. Remove Task")
    print("4. Show Statistics")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        show_tasks()

    elif choice == "2":
        add_task()

    elif choice == "3":
        remove_task()

    elif choice == "4":
        show_statistics()

    elif choice == "5":
     break
       

    else:
        print("Invalid choice. Try again.")
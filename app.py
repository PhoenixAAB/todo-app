from ToDoList.task import Task, ToDoList

def menu():
    todo = ToDoList()
    todo.load_from_csv()  

    while True:
        print("\n📋 To-Do List Menu 📋")
        print("1. Add Task")
        print("2. Remove Task")
        print("3. Edit Task Priority")
        print("4. Mark Task as Completed")
        print("5. Show Tasks")
        print("6. Save and Exit")

        try:
            choice = int(input("Enter your choice: "))
        except ValueError:
            print("⛔ لطفاً فقط عدد وارد کن!")
            continue

        if choice == 1:
            name = input("Task name: ")
            description = input("Description: ")
            time = input("Time (e.g. 8-9): ")
            priority = input("Priority (High/Medium/Low): ")
            task = Task(name, description, time, priority)
            todo.add_task(task)

        elif choice == 2:
            todo.show_tasks()
            try:
                index = int(input("Enter task number to remove: ")) - 1
                todo.remove_task(index)
            except ValueError:
                print("عدد درست وارد کن!")

        elif choice == 3:
            todo.show_tasks()
            try:
                index = int(input("Enter task number to edit priority: ")) - 1
                new_priority = input("Enter new priority: ")
                todo.edit_priority(index, new_priority)
            except ValueError:
                print("عدد درست وارد کن!")

        elif choice == 4:
            todo.show_tasks()
            try:
                index = int(input("Enter task number to mark as completed: ")) - 1
                todo.mark_completed(index)
            except ValueError:
                print("عدد درست وارد کن!")

        elif choice == 5:
            todo.show_tasks()

        elif choice == 6:
            todo.save_to_csv()
            print("✅ Saved! Goodbye 👋")
            break

        else:
            print("عدد بین 1 تا 6 وارد کن!")

if __name__ == "__main__":
    menu()
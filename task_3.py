"""Console-Based CRUD Application"""
task=[]
while True:
    print("=====task manager=====")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Exit")
    choice = int(input("Enter your choice (1-5): "))
    if choice == 1: 
        task_name = input("Enter task name: ")
        task.append(task_name)
        print("Task added successfully!")
    elif choice == 2:
        if not task:
            print("No tasks available.")
        else:
            print("Tasks:")
            for index, task_name in enumerate(task, start=1):
                print(f"{index}. {task_name}")      
    elif choice == 3:
        if not task:
            print("No tasks available to update.")
        else:
            task_index = int(input("Enter the task number to update: ")) - 1
            if 0 <= task_index < len(task):
                new_task_name = input("Enter the new task name: ")
                task[task_index] = new_task_name
                print("Task updated successfully!")
            else:
                print("Invalid task number.")   
    elif choice == 4:
        if not task:
            print("No tasks available to delete.")
        else:
            task_index = int(input("Enter the task number to delete: ")) - 1
            if 0 <= task_index < len(task):
                deleted_task = task.pop(task_index)
                print(f"Task '{deleted_task}' deleted successfully!")
            else:
                print("Invalid task number.")   
    elif choice == 5:
        print("Exiting the task manager. Goodbye!")
        break                  
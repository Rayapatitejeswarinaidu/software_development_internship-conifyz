"""Persistent CRUD Application"""

file = "tasks.txt"

# Read existing tasks
try:
    f = open(file, "r")
    tasks = f.read().splitlines()
    f.close()
except:
    tasks = []

while True:
    print("\n1. Add")
    print("2. View")
    print("3. Delete")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        task = input("Enter task: ")
        tasks.append(task)

        f = open(file, "w")
        for task in tasks:
            f.write(task + "\n")
        f.close()

    elif choice == "2":
        for i, task in enumerate(tasks, 1):
            print(i, task)

    elif choice == "3":
        n = int(input("Enter task number: "))
        tasks.pop(n - 1)

        f = open(file, "w")
        for task in tasks:
            f.write(task + "\n")
        f.close()

    elif choice == "4":
        break

    else:
        print("Invalid choice")
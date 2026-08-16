"""Number Pattern Generator"""
print("===== Number Pattern Generator =====")
print("1. Floyd's Triangle")
print("2. Fibonacci Pattern")
print("3. Pascal's Triangle")
print("4. Number Diamond")
while True:
    choice = int(input("Enter your choice (1-4): "))
    rows = int(input("Enter the number of rows: "))
    if choice == 1:
        print("\nFloyd's Triangle")
        num = 1
        for i in range(1, rows + 1):
            for j in range(i):
                print(num, end=" ")
                num += 1
            print()
    elif choice == 2:
        print("\nFibonacci Pattern")
        a, b = 0, 1
        for i in range(1, rows + 1):
            for j in range(i):
                print(a, end=" ")
                a, b = b, a + b
            print()
    elif choice == 3:
        print("\nPascal's Triangle")
        for i in range(rows):
            num = 1
            for s in range(rows - i):
                print(" ", end="")
            for j in range(i + 1):
                print(num, end=" ")
                num = num * (i - j) // (j + 1)
            print()
    elif choice == 4:
        print("\nNumber Diamond")
        for i in range(1, rows + 1):
            for s in range(rows - i):
                print(" ", end="  ")
            for j in range(1, i + 1):
                print(j, end=" ")
            for j in range(i - 1, 0, -1):
                print(j, end=" ")
            print()
        for i in range(rows - 1, 0, -1):
            for s in range(rows - i):
                print(" ", end="  ")
            for j in range(1, i + 1):
                print(j, end=" ")
            for j in range(i - 1, 0, -1):
                print(j, end=" ")
            print()
    else:
        print("Invalid Choice")
    again = input("\nDo you want to continue? (Y/N): ").strip().upper()
    if again != "Y":
        print("Thank you for using Number Pattern Generator!")
        break
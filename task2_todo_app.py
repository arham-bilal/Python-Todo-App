tasks = []
total = 0   # total tasks added
done = 0    # tasks completed


def show_progress():
    if total == 0:
        percent = 0
    else:
        percent = int(done / total * 100)
    bar = "#" * (percent // 5) + "-" * (20 - percent // 5)
    print("Progress: [" + bar + "] " + str(percent) + "% (" + str(done) + "/" + str(total) + " done)")


while True:
    print("\n1. Add task")
    print("2. View tasks")
    print("3. Remove completed task")
    print("4. Exit")
    choice = input("Choose an option (1-4): ")

    if choice == "1":
        task = input("Enter task: ")
        tasks.append(task)
        total = total + 1
        print("Task added:", task)

    elif choice == "2":
        if len(tasks) == 0:
            print("No tasks yet.")
        else:
            print("\nCurrent Tasks:")
            for i in range(len(tasks)):
                print(str(i + 1) + ". " + tasks[i])
        show_progress()

    elif choice == "3":
        if len(tasks) == 0:
            print("No tasks to remove.")
        else:
            print("\nCurrent Tasks:")
            for i in range(len(tasks)):
                print(str(i + 1) + ". " + tasks[i])
            num = int(input("Enter task number to remove: "))
            if num >= 1 and num <= len(tasks):
                removed = tasks.pop(num - 1)
                done = done + 1
                print("Removed:", removed)
                show_progress()
            else:
                print("Invalid number.")

    elif choice == "4":
        print("Goodbye!")
        break

    else:
        print("Invalid choice, try again.")

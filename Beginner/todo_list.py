# Define Functions
def add_task(tasks):
    tasks.append(input("\nType your new task here:\n"))
    input("Task added successfully!")
def view_tasks(tasks):
    for number, task in enumerate(tasks, start=1):
        print(number, task)
def remove_task(tasks):
    print("\n")
    view_tasks(tasks)
    remove = int(input("Which number do you want to remove?\n"))
    if remove >= 1 and remove <= len(tasks):
        removed = tasks.pop(int(remove-1))
        input("\nSuccessfully removed!\nPress enter to continue.")
    else:
        input("That number is not on the list.\nPress enter to continue.")

# Create list of tasks
tasks = []

# Main Loop
while True:
    print("TO-DO LIST:")
    choice = input("Which number you like to do?\n\n(1) Add Task\n(2) View Tasks\n(3) Remove Task\n(4) Quit\n\n")

    if choice == "1":
        add_task(tasks)
    elif choice == "2":
        view_tasks(tasks)
        input("Press enter to continue.")
    elif choice == "3":
        remove_task(tasks)
    elif choice == "4":
        break
    else:
        print("Invalid Input. Try Again.")
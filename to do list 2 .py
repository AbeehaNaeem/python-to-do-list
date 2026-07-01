print("""
Welcome to the to do list app
1. Add Task
2. Remove Task
3. Display Tasks
4. Mark Tasks completed
5. Exit""")


Tasks = []
Completed = []

def add_task():
    while True:
        task = input("Enter your task or exit to quit:").lower()
        if task == "exit":
            break
        Tasks.append(task)

def display_tasks():
    if not Tasks:
        print("No tasks added")
    for i in range(len(Tasks)):
        print(i+1, Tasks[i])


def remove_task():
    while True:
        try:
            remove = input("Enter the task number you want to remove or exit to exit")
            if remove.lower() == "exit":
                break
            if not Tasks:
                print("You have not added any tasks")
                break
            removed = int(remove)
            Tasks.pop(removed - 1)
        except ValueError:
            print("Invalid input, please enter a number")
            continue
        except IndexError:
            print("Invalid input, the task you entered does not exist")
            continue

def mark_completed_tasks():
    while True:
        try:
            if not Tasks:
                print("You have not added any tasks")
                break
            mark = input("Enter the task number you want to mark as completed: or exit to exit")
            if mark.lower() == "exit":
                break
            marks = int(mark)
            Completed.append(Tasks[marks-1])
            Tasks.pop(marks - 1)
            for i in range(len(Completed)):
                print("Completed tasks:",i+1,"." , Completed[i])
        except IndexError:
            print("Invalid input, the task number you entered is invalid")
            continue
        except ValueError:
            print("Invalid input, please enter a number")
            continue

def exit_program():
        print("Goodbye")
        exit()
while True:
    choice = input("""
    Press 1 to add a task to your to do list
    Press 2 to remove a task from your to do list
    Press 3 to display tasks
    Press 4 to mark them completed
    Press 5 to exit
     What would you like to do?""")
    if choice == "1":
        add_task()
    elif choice == "2":
        remove_task()
    elif choice == "3":
        display_tasks()
    elif choice == "4":
        mark_completed_tasks()
    elif choice == "5":
        exit_program()
    else:
        print("Invalid input, please enter a number from 1 to 5")







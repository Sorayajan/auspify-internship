
import json
tasks = []
def save_task():
    with open("tasks.json", "w") as file:
        json.dump(tasks, file)

def load_task():
    try:
        with open("tasks.json", "r") as file:
         return json.load(file)
    except FileNotFoundError:
        return []

def add_task():
    while True:


        title = input("Enter a task( or q to quit): ")
        if title.lower() == "q":
            break
        task = {"title":title  ,"done": False }
        tasks.append(task)
def show_task():
    for number, task in enumerate(tasks, start=1):
        if task['done']:
            status ="[X]"
        else:
            status ="[ ]"

        print(f"{number}: {status}- {task['title']}")

def mark_done():
    if len(tasks) == 0:
        print("You have no task to mark")
        return
    show_task()
    try:
        choice=int(input("Which task number is done: "))
    except ValueError:
        print("Please enter a valid number")
        return
    if 1 <= choice <= len(tasks):
        tasks[choice-1]["done"]= True
        print("Tasks mark as done")
    else:
        print("That task number does not exist")
    
def delete_task():
    if len(tasks) ==0:
        print("You have no task to delete")
        return
    show_task()
    try:
        choice = int(input("Which task number do you want to delete: "))
    except ValueError:
        print("Please enter a valid number")
        return
    if 1<=  choice <=len(tasks):
        removed =tasks.pop(choice-1)
        print("Deleted: ", removed['title'])
    else:
        print("The task number does not exist")

def show_menu():
    print("-------Todo task--------------")
    print("1.Add task")
    print("2.View task")
    print("3.Mark task as done")
    print("4.Delete a task")
    print("5. Quit")
    return input("Choose 1, 2, 3, 4 or 5: ")
tasks = load_task()
while True:
    choice = show_menu()

    if choice== "1":
        add_task()
    elif choice == "2":
        show_task()
    elif choice == "3":
        mark_done()
    elif choice == "4":
        delete_task()
    elif choice =="5":
        save_task()
        print("Goodbye! ")
        break
    else:
        print("Please choose 1, 2, 3, 4 or 5 ")











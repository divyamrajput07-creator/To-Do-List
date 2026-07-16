tasks=[]

def show_task():
    if len(tasks) == 0:
        print("\nYour TO-DO List Is Empty\n")
        return
    print("Your TO-DO List")
    for i, task in enumerate(tasks, start=1):
        status ="✅" if task["done"] else " "
        print(f"[{status}] {i}. {task['text']}")
        print()
    
def add_task():
    text=input("Enter the task you want to add in your TO-DO list:").strip()
    if text:
        tasks.append({"text": text, "done": False})
        print("Task Added")

def delete_task():
    show_task()
    if len(tasks) == 0:
        return
    try:
        delete=int(input("Enter the number of task you want to delete from your TO-DO list"))
        removed=tasks.pop(delete-1)
        print(f"Deleted, {removed['text']}\n")

    except (ValueError, IndexError):
        print("Invalid text written as per your TO-DO list")

def complete_task():
    show_task()
    if len(tasks) == 0:
       return
    try:
        complete=int(input("Enter the number of the task you want to mark done ✅ "))
        tasks[complete-1]["done"] = True
        print("Task added succesfully to your TO-DO list")
    except (ValueError, IndexError):
        print("Invalid Text written as per your TO-DO list")

def main():
    menu = """
1. View Tasks
2. Add Tasks
3. Marks Tasks
4. Delete Tasks
5. Exit
"""
    while True:
        print(menu)
        choice = input("Choose the number: ").strip()

        if choice == "1":
            show_task()
        elif choice == "2":
            add_task()
        elif choice == "3":
            complete_task()
        elif choice == "4":
            delete_task()
        elif choice == "5":
            print("Good Bye ☺️")
            break
        else:
            print("Invalid Number Chosen")


if __name__ == "__main__":
    main()




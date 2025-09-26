#to-do-list application
TASKS_FILE = "tasks.txt"


def display_menu():
    print( "\n=====To-Do List Application=====")
    print( "1. Add Task")
    print( "2. view task")
    print( "3. Mark Task as Completed")
    print( "4. Delete Task")
    print( "5. Exit Task")






def add_task():
    task = input ( "Enter the task:")
    if task : # only save non-empty tasks
        with open("TASK.FILE", 'a') as file:
            file.write(task + '| [ ]\n') # store format : Task | Status
        print( f"Task '{task}' added to the list.")
    else:
        print( "Task cannot be empty. Please enter a valid task.")    
       
       
       
       
        
def view_tasks():
    try:
        with open("TASK_FILE", 'r') as file:
            tasks = file.readlines()
            if not tasks:
                print( "No tasks in the list. Add some tasks first!")
            else:
                print( "=== your task ===")
                for i, task in enumerate(tasks, start=1):
                   
                 print(f"{i}. {task.strip()}")  # Completed tasks in green
                    
    except FileNotFoundError:
        print("No tasks found. Your to-do list is empty.")
        
        
        
def mark_task_completed():
    try:
        with open ("TASK.FILE", 'r') as file:
            tasks = file.readlines()
            if not tasks:
                print( "No tasks availabile to mark as completed.")
                return
            
            print("\n====Mark Task as completed =====") 
            for i, task in enumerate(tasks, start=1):
                print(f"{i}. {task.strip()}")
                
            choice = input( "Enter the  task number to mark as completed:")
            
            
            if not choice.isdigit() or int(choice) < 1 or int(choice) > len(tasks):
                print(  "Invalid choice. Please enter a valid number.")
                return
            choice  = int(choice)
            
            if 1<= choice <= len(tasks):
                if  "[✔]" in tasks[choice -1].endswith("[Completed]\n"):
                    print( "Task is already marked as completed.")   
                      
                else:
                    tasks[choice -1] = tasks[choice -1].strip() + " [Completed]\n"
                    with open("TASK.FILE", 'w') as file:
                        file.writelines(tasks)
                    print(f"Task {choice} marked as completed.")
            else:
                print("Invalid choice. Please enter a valid number.")
    except FileNotFoundError:
        print("No tasks found. Your to-do list is empty.")    
        

def delete_task():
    try:
        with open("TASK.FILE",'r') as file:
            task = file.readlines()
            
        if not task:
            print("No tasks availabile to delete.")
            return
        print("\n====Delete Task====")
        for i, task in enumerate(task, start=1):
            print(f"{i}.strip()")
            
        choice = input("Enter the task number to delete:")
        
        if not choice.isdigit():
            print("Invalid choice.Enter a number:")
            return
        choice = int(choice)
        
        if 1<= choice <= len(task):
            removed = task.pop(choice-1)
            with open("TASK.FILE", 'w') as file:
                file.writelines(task)
                
            print(f"Task '{removed.strip()}' deleted from the list.")
        else:
            print("Invalid task number")
            
    except FileNotFoundError:
        print("No tasks found. Your to-do list is empty.")
                             
 
      
        
def main():
    while True:
        display_menu()
        choice = input("Enter your choice (1-5): ")
        if choice == '2':
            print("Viewing To-Do List...")
                  # Code to view the to-do list
        elif choice == '1':
            print("Adding a new task...")
                  # Code to add a new task)    
        elif choice == '3':
            print("Marking a task as completed..")
                    # Code to mark a task as completed
        elif choice == '4':
            print("Deletingt a task...")
                    # Code to delete a task
        elif choice == '5':
            print("Exiting the application. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number between 1-5.")   
        
if __name__ == "__main__":
    main()    
       

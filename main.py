### Todo List Application ###

# List to store all tasks.
tasks = [] 

# Function: Add a Task.
#-----------------------------------
def add_task():
    try:
        task = input("Enter the task: ").strip()
        if task == "":
            print ("⮽ Task cannot be empty.")
        elif task.isdigit():
            print("⮽ Task cannot be a number")
        else:
            tasks.append({"Task":task})
            print(f"\n☑ Task '{task}' added successfuly!.")
    except:
        print("ERROR while adding a task.")
    finally:
        print("--------------------------------")
        print("--------------------------------")
        
        
#Function: View Tasks.
#-----------------------------------
def view_tasks():
    try:
        if len(tasks) == 0:
            print("No tasks to view!")
        else:
            print("\nYour Tasks:\n")
            for i,t in enumerate(tasks, start=1):
             print(f"{i}. {t['Task']}")
    except:
        print("EROOR while viewing a task!")
    finally:
        print("--------------------------------")
        print("--------------------------------")
        
        
#Function : Delete a Task:
#-----------------------------------
def delete_task():
    try:
        if len(tasks)==0:
            print("No tasks to delete!")
        else:
            print("\nTasks List:\n")
            for i,t in enumerate(tasks, start=1):
                print(f"{i}.{t['Task']}")
            num=int(input("\nEnter the task number to delete: "))
            tasks.pop(num -1)
            print(f"☑ Task '{num}' deleted!.")
    except:
        print("EROOR while deleting a task!")
    finally:
        print("--------------------------------")
        print("--------------------------------")
        
## Main Menu       
#-----------------------------------
def main():
    while True:
       
        print("\n*** Welcome to Todo Application! ***\n")
        print("1 => Add a Task.")
        print("2 => View Tasks.")
        print("3 => Delete a Task.")
        print("4 => Exit \n")
        
        try:
            user_choice=int(input("Enter your choice: "))
        except:
            print("Wrong choice, please choose an option (1-4) :")
            continue
        finally:
            print("--------------------------------")
            print("--------------------------------")

        if user_choice ==1:
            add_task()
        elif user_choice == 2:
            view_tasks()
        elif user_choice ==3:
            delete_task()
        elif user_choice==4:
            print("Goodbye!. See you soon !")
            break
        else:
            print("Wrong choice, please choose an option (1-4) :")


# Run the program            
main()
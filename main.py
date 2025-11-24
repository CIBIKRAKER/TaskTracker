import json
import os
import task
import logic
import datetime 



def main():

    print("---Welcome to the Task Tracker---\n")
    print("1. Create a new task!")
    print("2. Update an existing Task!")
    print("3. Delete a Task!")
    print("4. See your Tasks!")
    print("5. Exit!")

    logic_task = logic.LogicTask()

    if os.path.exists("tasks.json"):
        try:
            with open("tasks.json", "r") as f:
                logic_task.tasks_list = json.load(f)
        except json.JSONDecodeError:
            logic_task.tasks_list = []
    else:
        logic_task.tasks_list = []

    taskFinished:bool
    
    while True:

        userInput = input("Please enter a number between 1-5 to proceed: ")
        print("----------------------------------------")

        if userInput == '1':

            description = input("Enter task description: ")
            new_task = task.Task(description)

            logic_task.add_tasks(new_task)

            print("\nTask added successfully!")

        if userInput == '2':
            print("Updating an existing Task")

            task_id = int(input("Enter the Task ID to update: "))

            current_task = next((task for task in logic_task.tasks_list if task["id"] == task_id), None)

            changeDescription = input("Do you want to change the description: ").lower()



            if(changeDescription == "yes"):
                new_description = input("Enter the new description: ")
            else:
                
                new_description = current_task["description"] 
                

            taskFinished_input = input("Is the task finished? (yes/no): ").lower()

            if taskFinished_input == 'yes':
                taskFinished = True
            else:
                taskFinished = False

            updatedAt = datetime.datetime.now()

            

            logic_task.update_tasks(task_id, updatedAt, new_description, taskFinished)

            print("\nTask updated successfully!")

        if userInput == '3':
            print("Deleting a Task")
            task_id = int(input("Enter the Task ID to delete: "))
            logic_task.delete_tasks(task_id)
            print("\nTask deleted successfully!")
            print("\nDisplaying all Tasks\n")
        if userInput == '4':
            print("----------------------------------------")
            logic_task.display_tasks()
            
        if userInput == '5':
            break
        print("----------------------------------------")
        print("\n---Welcome to the Task Tracker---\n")
        print("1. Create a new task!")
        print("2. Update an existing Task!")
        print("3. Delete a Task!")
        print("4. See your Tasks!")
        print("5. Exit!")
   
if __name__ == "__main__":
    main()


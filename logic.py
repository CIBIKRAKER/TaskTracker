import os
import task
import datetime
import json

class LogicTask:

    def __init__(self):
        self.tasks_list = []

    def add_tasks(self, task:task.Task):
        self.tasks_list.append(task)

        
        if os.path.exists("tasks.json"):
            try:
                with open("tasks.json", "r") as f:
                        self.tasks_list = json.load(f)
            except json.JSONDecodeError:
                self.tasks_list = []

        if self.tasks_list:
            max_id = max(task["id"] for task in self.tasks_list)
            new_id = max_id + 1
        else:
            new_id = 1


            
        self.tasks_list.append({
            "id": new_id,
            "description": task.description,
            "taskFinished": task.taskFinished,
            "createdAt": task.createdAt.strftime("%Y-%m-%d %H:%M"),
            "updatedAt": task.updatedAt.strftime("%Y-%m-%d %H:%M")
        })

        with open("tasks.json", "w") as f:
            json.dump(self.tasks_list, f, indent=4)
        
        return self.tasks_list

    def update_tasks(self, task_id:int, updatedAt:datetime.datetime, description:str, taskFinished:bool):
        
        if os.path.exists("tasks.json"):
            try:
                with open("tasks.json", "r") as f:
                        self.tasks_list = json.load(f)
            except json.JSONDecodeError:
                self.tasks_list = []
        else:
            self.tasks_list = []    
        
        for task in self.tasks_list:
            if task["id"] == task_id:
                task["description"] = description
                task["updatedAt"] = updatedAt.strftime("%Y-%m-%d %H:%M")
                task["taskFinished"] = taskFinished
            
        with open("tasks.json", "w") as f:
            json.dump(self.tasks_list, f, indent=4)

        return self.tasks_list
        
    def delete_tasks(self, task_id:int):
        if os.path.exists("tasks.json"):
            try:
                with open("tasks.json", "r") as f:
                        self.tasks_list = json.load(f)
            except json.JSONDecodeError:
                self.tasks_list = []
        else:
            self.tasks_list = []    

        for tasks in self.tasks_list:
            if tasks["id"] == task_id:
                self.tasks_list.remove(tasks)

        with open("tasks.json", "w") as f:
            json.dump(self.tasks_list, f, indent=4)

        return self.tasks_list

    def display_tasks(self):
        if os.path.exists("tasks.json"):
            try:
                with open("tasks.json", "r") as f:
                        self.tasks_list = json.load(f)
            except json.JSONDecodeError:
                self.tasks_list = []
        else:
            self.tasks_list = []    

        for tasks in self.tasks_list:
            print(f"ID: {tasks['id']}, Description: {tasks['description']}, Finished: {tasks['taskFinished']}, Created At: {tasks['createdAt']}, Updated At: {tasks['updatedAt']}")

    


        




    



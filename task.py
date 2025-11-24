import json
from datetime import datetime

class Task:
    id_counter = 1
    id:int
    description:str
    taskFinished:bool
    createdAt:datetime
    updatedAt:datetime

    def __init__(self, description:str):
        self.description = description
        self.taskFinished = False
        self.createdAt = datetime.now()
        self.updatedAt = datetime.now()

    def markAsFinished(self):
        self.taskFinished = True
        self.updatedAt = datetime.now() 

    

    def __str__(self):
        return f"Task(id={self.id}, description='{self.description}', taskFinished={self.taskFinished}, createdAt='{self.createdAt.strftime("%Y-%m-%d %H:%M")}', updatedAt='{self.updatedAt.strftime("%Y-%m-%d %H:%M")}')"

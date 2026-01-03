from Backend.task import Task
import json

class Manager:
    def __init__(self):
        self.stack = []
        self.file_path = "/home/w4sp/Projects/ToDo-App/tasks.json"

    def init_stack(self):
        with open(self.file_path, "r") as file:
            self.stack = json.load(file)

    def write_stack(self):
        with open(self.file_path, "w") as file:
            json.dump(self.stack, file)

    def add_task(self, task: Task):
        self.stack.append(task.task)
    
    def replace_task(self, id, task: Task):
        self.stack[id] = task

    def delete_task(self, id):
        self.stack.pop(id)

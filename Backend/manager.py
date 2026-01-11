from .task import Task
import os
import json

class Manager:
    def __init__(self):
        self.stack = []
        self.file_path = os.path.expanduser("~/Documents/tasks.json")

    def init_stack(self):
        with open(self.file_path, "r") as file:
            self.stack = json.load(file)

    def write_stack(self):
        with open(self.file_path, "w") as file:
            json.dump(self.stack, file)

    def add_task(self, task: Task):
        self.stack.append(task.task)
    
    def replace_task(self, id, task: Task):
        for i in range(len(self.stack)):
            if self.stack[i]["id"] == id:
                self.stack[i] = task.get_task().task
                break

    def update_task(self, id, task):
        for i in range(len(self.stack)):
            if self.stack[i]["id"] == id:
                self.stack[i] = task

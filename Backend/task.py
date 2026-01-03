class Task:
    def __init__(self, id, name: str, description: str, status: int, priority: int):
        self.task = {
            "id" : id,
            "name" : name,
            "description" : description,
            "status" : status, 
            "priority" : priority
        }
    
    def update_task(self, **kwargs):
        for i in kwargs:
            self._task[i] = kwargs[i]

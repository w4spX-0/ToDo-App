class Task:
    def __init__(self, id, name: str, description: str, start: tuple, end: tuple, status: int, priority: int):
        self.task = {
            "id" : id,
            "name" : name,
            "description" : description,
            "start-time" : start,
            "end-time" : end, 
            "status" : status, 
            "priority" : priority
        }
    
    def update_task(self, **kwargs):
        for i in kwargs:
            self._task[i] = kwargs[i]

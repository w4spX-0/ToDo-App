from Backend.manager import Manager
from Backend.task import Task

cont = ""
id = 0

manager = Manager()
manager.init_stack()

while cont != "q":
    cont = input("Press any key except q to continue: ")
    
    if cont == "q":
        continue
    elif cont == "disp":
        for i in manager.stack:
            for j in i:
                print(f"{j}: {i[j]}")
    else:
        name = input("Enter the name of the task: ")
        description = input("Enter the description of the task: ")
        status = int(input("Enter the status of the task: ")) # 0 -> Not started, 1 -> Started, 2 -> Paused, 3 -> Finished
        priority = int(input("Enter the priority of the task: ")) # 0 -> None 1 -> Low, 2 -> Medium, 3 -> High


        task = Task(id, name, description, status, priority)
        manager.add_task(task)
        id += 1

manager.write_stack()

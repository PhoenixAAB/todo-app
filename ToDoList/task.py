import csv

class Task:
  def __init__(self,name,description,time,priority,completed=False):

    self.name=name
    self.description=description
    self.time=time
    self.priority=priority
    self.completed=completed

  def __str__(self):
    status_icon="✅"if self.completed else "❌"  
    return f"{self.name} | {self.description} | {self.time} | {self.priority} | {status_icon}"
  


class ToDoList:
  def __init__(self):
    self.tasks=[]  

  def add_task(self,task):
    self.tasks.append(task)

  def remove_task(self,index):
    if 0<= index <len(self.tasks):
      del self.tasks[index]
    else:
      print("enter valid number")

  def edit_priority(self,index,new_priority):
    if 0 <= index < len(self.tasks):
      self.tasks[index].priority = new_priority 
    else:
        print("enter valid number")    

  def mark_completed(self,index,done=True) :
    if 0 <= index < len(self.tasks):
        self.tasks[index].completed = done
    else:
        print("enter valid number")

  def show_tasks(self):
    if not self.tasks:
      print("list is empty")
    else:
      print("Number | Name | Description | Time | Priority | Status")
      print('-'*70)
      for i,task in enumerate(self.tasks):
        print(f"{i+1:^6} | {task}")

  def save_to_csv(self, filename="tasks.csv"):
    with open(filename,mode='w', encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["Name", "Description", "Time", "Priority", "Completed"])
        for task in self.tasks:
            writer.writerow([
              task.name,
              task.description,
              task.time,
              task.priority,
              "1" if task.completed else "0"
                ])

  def load_from_csv(self, filename="tasks.csv"):
    try:
      with open(filename,encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
          task = Task(
              name=row["Name"],
              description=row["Description"],
              time=row["Time"],
              priority=row["Priority"],
              completed=(row["Completed"] == "1")
          )
          self.add_task(task)
    except FileNotFoundError:
      print(f"{filename} not found. Starting with an empty task list.")
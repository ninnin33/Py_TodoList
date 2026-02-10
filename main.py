from datetime import datetime
import json
class Todolist:
    def __init__(self):
        self.tasks=[]
        self.filename="task.json"
    def add_task(self, description):
        """Add new tasks"""
        task = {
            'id' : len(self.tasks) + 1,
            'description' : description,
            'completed' : False,
            'created_at' : datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        self.tasks.append(task)
        self.save_task()
        
        print(f"\nTask {description} has been added succesfully!\n")
    def view_tasks(self):
        """View All Tasks"""
        if not self.tasks:
            print("\n No Tasks Found\n")
            return
        else :
            for task in self.tasks:
                print(f"{task['id']}. {task['description']} {task['created_at']}")
                
    def search_task(self,task_id):
        """Search field Tasks"""
        for task in self.tasks:
            if task['id'] == task_id:
                print(f"Task is search successfully {task_id}")
                return
    def delete_task(self,task_id):
        """Which task do you want to Delete"""
        for task in self.tasks:
            if task['id'] == task_id:
                self.tasks.remove(task)
                self.save_task()
                print(f"Task {task_id} has been deleted")
                return
        print("Task did not delete")
    def save_task(self):
            """Save to json file"""
            data = {
                'tasks' : self.tasks,
                
            }
            with open(self.filename, "w") as file:
                json.dump(data,file)
    def load_task(self):
        """Load task from file if it exist"""
        try:
            with open(self.filename, 'r') as file:
                data = json.load(file)
                self.tasks = data.get('tasks',[])
        
        except FileNotFoundError:
            self.tasks = []
    def update_task(self, task_id, new_description):
        for task in self.tasks:
            if task['id'] == task_id:
                task['description'] = new_description
                self.save_task()
                print("Update succesfully!!")
                return
        print("Invalid ID please try again")
def main():
        todo = Todolist()
        todo.load_task()
        
        while True:
            print("\n====> To-Do List Application <====\n") 
            print("1. Add task")       
            print("2. View Task")
            print("3. Search Task")
            print("4. Delete Task")
            print("5. Update Task")
            print("6. Exit")

            choice = input("\nEnter Your Choice(1-6) : ")

            if choice == '1':
                description = input("Enter Task Description : ")
                todo.add_task(description=description)
            elif choice == '2':
                print("\n===> This is all Task <===\n")
                todo.view_tasks()
               
            elif choice == '3':
                try:
                    task_id = int(input("Enter task id to search : "))
                    todo.search_task(task_id=task_id)
                except ValueError:
                    print("Please Enter a valid task id : ")
            elif choice == '4':
                try:
                    task_id = int(input("Enter task id you want to delete : "))
                    todo.delete_task(task_id=task_id)
                except ValueError:
                    print("Please enter a valid task id!")
            elif choice == '5':
                try:
                    task_id = int(input("Enter a task id to update : "))
                    new_des = input("Enter a new Description for this task : ")
                    todo.update_task(task_id=task_id, new_description=new_des)
                except ValueError:
                    print("Please enter a valid task id : ")
            elif choice == '6':
                print("Thank you for using the To-Do list Apllication")
                break
            else:
                print("Invalid task id please try again : ")
if __name__ == '__main__':
        main()
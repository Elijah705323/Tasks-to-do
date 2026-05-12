import os
import time


TODO_FILE = "spravy.txt"


def show_tasks():
   try:
     with open(TODO_FILE, 'r', encoding = 'utf-8') as file:
         tasks = file.readlines()
   except FileNotFoundError:
      print("The file does not exist. No tasks to do!")
      return
 
   if not tasks:
      print("The list of tasks is empty, you are good to go!")
   else:
      print("\n Your tasks for today:")
      for i, task in enumerate(tasks, 1):
         print(f"{i}. {task.strip()}")
      print("-" * 25)



def add_task():
   new_task = input("What task do you want to add to your list?(For example: to take a dog for a walk): ")
   if  new_task:
      with open(TODO_FILE, 'a', encoding='utf-8') as file:
         file.write(new_task + "\n")
      print(f"A New task {new_task} was added!")
   else:
      print("You didn't type anthing, the task was not added")



def clear_tasks():
   if os.path.exists(TODO_FILE):
      confirm = input("WARNING, are you sure that you want to clear all your tasks? (yes/no): ").lower()
      if confirm == 'yes':
         with open(TODO_FILE, 'w', encoding='utf-8') as file:
             file.write("")
             print("All tasks were deleted succesfully! (The file was cleared).")
      else:
         print("The clearence was canceled.")
   else:
      print("The file does not exist, nothing to delete.")


def todo_list_app():
   print("\n ⭐Your To-DO LIST🌟")
   while True:
      print("\n--- Menu ---")
      print("1 - Show all your tasks")
      print("2 - Add a new task")
      print("3 - Clear all tasks")
      print("4 - Leave the programm")

      choice = input("Choose one of the options(1-4): ")

      if choice == '1':
         show_tasks()
      elif choice == '2':
         add_task()
      elif choice == '3':
         clear_tasks()
      elif choice == '4':
         print("Thank you for using our programm! See you")
         break
      else:
         print("Wrong choice, try again (1, 2, 3, or 4)")

if __name__ == "__main__":
      todo_list_app()



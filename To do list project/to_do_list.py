tasks = []


#for i in tasks:
 #   print(i)
    
while True:
    print("\n1. Add a task")
    print("2. View tasks")
    print("3. Remove a task")
    print("4. Exit")
    choice = input("Choose an option: ")
    
    if choice == "1":
        task = input("Enter a task: ")
        tasks.append(task)
        
    elif choice == "2":
         print("\nYour To-Do List:")
         for i, task in enumerate(tasks, 1):
             print(f"{i}. {task}")
             
    elif choice == "3":
        for i in enumerate(tasks, 1):
            print(f"{i}. {task}")
        remove_index = int(input("Enter the task number to remove: ")) - 1
        if 0 <= remove_index < len(tasks):
            removed = tasks.pop(remove_index)
            print(f"Removed: {removed}")
        else:
            print("Invalid number!")
    elif choice == "4":
        print("Goodbye")
        break
    
        
    
    
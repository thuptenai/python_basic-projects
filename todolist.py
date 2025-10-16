task = []
#add a funtion whichwill loop continuly adding in the task list

task_number = 0
while True:
        new_task = input(f"enter do your task" + {task_number})
        task_number+=1
        task.append(new_task + task_number)
        print("your task is added")
        another_task = input("do you want to add more task y/n")
        if another_task == 'n':
            exit()
        else:
           print("enter a valid input")
#add task as much as needed after
#ask if task completed
        while True:
                completion = input("is your task completed y/n")
                if completion == 'y':
                    task.remove(new_task)
                    print("your task is done")
                    break
                elif completion == 'n':
                        print("your task is not not done")
                else:
                    print("enter a valid input")



#remove task if complted
#if no then ask again till completed
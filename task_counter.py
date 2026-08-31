def task_counter(todo):
    task_list = []
    for key in todo:
        key = key.split('_')[1]
        task_list.append(int(key))
    
        if len(task_list) > 0:
               task_list = max(task_list)
        else:
            print("task list is empty")
            task_list = 0
    
    return task_list
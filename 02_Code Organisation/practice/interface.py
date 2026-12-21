def display(title):
    print(f"Task: {title}")

def display_tasks(tasks):
    for task in tasks:
        print(f"Title: {task['title']}, IsCompleted: {task['is_completed']}")


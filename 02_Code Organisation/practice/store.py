def create_task(title):
    return {
        "title": title,
        "is_completed": False
    }

def add_task(tasks=[], title=""):
    task = create_task(title)
    tasks.append(task)
    return task


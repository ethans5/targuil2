def task_manager():
    tasks = {}
    def add_task(name, status="incomplete"):
        if not isinstance(name, str) or not name:
            raise ValueError("task must be non null string.")
        tasks[name] = status
        return dict(tasks)
    def get_tasks():
        return dict(tasks)
    def complete_task(name):
        if name not in tasks:
            raise KeyError(f"unknown task: {name}")
        tasks[name] = "complete"
        return dict(tasks)
    return {
        "add_task": add_task,
        "get_tasks": get_tasks,
        "complete_task": complete_task,
    }

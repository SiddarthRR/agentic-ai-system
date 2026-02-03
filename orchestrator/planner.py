def plan_task(task: str):
    return {
        "task": task,
        "steps": ["retriever", "analyzer", "controller", "writer"],
        "retry_allowed": True
    }

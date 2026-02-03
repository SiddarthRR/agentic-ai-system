def decide(output):
    if len(output) < 30:
        return "retry"
    return "accept"

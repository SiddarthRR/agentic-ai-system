def batch(messages, size=5):
    for i in range(0, len(messages), size):
        yield messages[i:i+size]

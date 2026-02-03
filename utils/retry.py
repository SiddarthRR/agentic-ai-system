def should_retry(count, max_retries=3):
    return count < max_retries

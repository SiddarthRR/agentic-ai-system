import asyncio

async def event_stream():
    # Agent lifecycle events
    events = [
        "Controller accepted output",
        "Writer started"
    ]

    for event in events:
        yield f"data: EVENT::{event}\n\n"
        await asyncio.sleep(0.7)

    # Final answer (token-wise)
    final_answer = (
        "Agentic AI systems use multiple specialized agents "
        "that coordinate with each other to solve complex tasks."
    )

    for word in final_answer.split():
        yield f"data: FINAL::{word}\n\n"
        await asyncio.sleep(0.2)

    # Completion signal
    yield "event: done\ndata: COMPLETE\n\n"

"""Keyboard input that does not block the async session timers."""
import asyncio


async def ask(prompt=""):
    # input() runs in a separate thread, so while the client is typing,
    # the session timers keep working.
    return await asyncio.to_thread(input, prompt)

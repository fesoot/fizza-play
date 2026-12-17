"""Game sessions: every busy PC has its own async timer."""
import asyncio
import time

from config import FILE_COMPUTERS, SECONDS_PER_HOUR
from storage import load_file, save_file

_tasks = {}  # PC name -> asyncio task


def _release(pc):
    computers = load_file(FILE_COMPUTERS, {})
    if pc in computers:
        computers[pc].update({"busy": False, "player": None, "start": None, "end": None})
        save_file(FILE_COMPUTERS, computers)


async def _timer(pc, seconds, player):
    await asyncio.sleep(seconds)
    _release(pc)
    _tasks.pop(pc, None)
    print(f"\n>>> {pc} свободен! (сеанс игрока {player} закончился)")


def _start_timer(pc, seconds, player):
    _tasks[pc] = asyncio.create_task(_timer(pc, seconds, player))


def start_session(pc, player, hours):
    """Marks the PC as busy and starts the timer in the background.
    Must be called from async code."""
    seconds = hours * SECONDS_PER_HOUR
    now = time.time()
    computers = load_file(FILE_COMPUTERS, {})
    computers[pc].update({"busy": True, "player": player,
                          "start": now, "end": now + seconds})
    save_file(FILE_COMPUTERS, computers)
    _start_timer(pc, seconds, player)


def end_session(pc):
    """Ends a session early. Returns (player, played game hours) or None."""
    computers = load_file(FILE_COMPUTERS, {})
    info = computers.get(pc)
    if not info or not info.get("busy"):
        return None
    player = info.get("player")
    start = info.get("start")
    hours = round((time.time() - start) / SECONDS_PER_HOUR, 1) if start else 0
    task = _tasks.pop(pc, None)
    if task:
        task.cancel()
    _release(pc)
    return player, hours


def restore_sessions():
    """On startup: frees PCs whose time is over and restarts the other timers."""
    computers = load_file(FILE_COMPUTERS, {})
    for pc, info in computers.items():
        if not info.get("busy"):
            continue
        player = info.get("player")
        end = info.get("end")
        left = (end - time.time()) if end else 0
        if left <= 0:
            _release(pc)
            print(f"{pc} освобождён: время сеанса {player} вышло.")
        else:
            _start_timer(pc, left, player)
            print(f"{pc}: сеанс {player} продолжается, осталось {round(left)} сек.")

"""Decorators. All of them wrap async functions (async def)."""
import asyncio
import functools
from datetime import datetime

from config import FILE_LOG
from security import check_admin_password
from ui import ask


def write_log(text):
    with open(FILE_LOG, "a", encoding="utf-8") as f:
        f.write(f"[{datetime.now().strftime('%d.%m %H:%M:%S')}] {text}\n")


def log_call(func):
    """Writes every call of the function to log.txt."""
    @functools.wraps(func)
    async def wrapper(*args, **kwargs):
        write_log(f"call {func.__name__}{args if args else ''}")
        return await func(*args, **kwargs)
    return wrapper


def handle_errors(func):
    """Keeps the program from crashing on an unexpected error."""
    @functools.wraps(func)
    async def wrapper(*args, **kwargs):
        try:
            return await func(*args, **kwargs)
        except asyncio.CancelledError:
            raise
        except Exception as error:
            print(f"\nВнутренняя ошибка: {error}")
            write_log(f"ERROR in {func.__name__}: {error!r}")
    return wrapper


def require_admin_password(func):
    """Asks for the admin password (3 attempts) before running the function."""
    @functools.wraps(func)
    async def wrapper(*args, **kwargs):
        for attempt in range(3):
            password = (await ask("Пароль администратора: ")).strip()
            if check_admin_password(password):
                print("Доступ разрешен.")
                return await func(*args, **kwargs)
            print(f"Неверный пароль. Осталось попыток: {2 - attempt}")
        print("Доступ запрещен.")
    return wrapper

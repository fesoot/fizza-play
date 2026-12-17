"""Декораторы. Все они работают с асинхронными функциями (async def)."""
import asyncio
import functools
from datetime import datetime

from config import FILE_LOG
from security import проверить_пароль_админа
from ui import ввод


def записать_лог(текст):
    with open(FILE_LOG, "a", encoding="utf-8") as f:
        f.write(f"[{datetime.now().strftime('%d.%m %H:%M:%S')}] {текст}\n")


def лог(функция):
    """Записывает в log.txt каждый вызов функции."""
    @functools.wraps(функция)
    async def обертка(*args, **kwargs):
        записать_лог(f"вызов {функция.__name__}{args if args else ''}")
        return await функция(*args, **kwargs)
    return обертка


def обработка_ошибок(функция):
    """Не даёт программе упасть из-за неожиданной ошибки."""
    @functools.wraps(функция)
    async def обертка(*args, **kwargs):
        try:
            return await функция(*args, **kwargs)
        except asyncio.CancelledError:
            raise
        except Exception as ошибка:
            print(f"\nВнутренняя ошибка: {ошибка}")
            записать_лог(f"ОШИБКА в {функция.__name__}: {ошибка!r}")
    return обертка


def требует_пароль_админа(функция):
    """Перед запуском функции просит пароль админа (3 попытки)."""
    @functools.wraps(функция)
    async def обертка(*args, **kwargs):
        for попытка in range(3):
            пароль = (await ввод("Пароль администратора: ")).strip()
            if проверить_пароль_админа(пароль):
                print("Доступ разрешен.")
                return await функция(*args, **kwargs)
            print(f"Неверный пароль. Осталось попыток: {2 - попытка}")
        print("Доступ запрещен.")
    return обертка

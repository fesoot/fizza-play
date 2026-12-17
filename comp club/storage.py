"""Работа с JSON-файлами."""
import json
import os

from config import (FILE_USERS, FILE_COMPUTERS, FILE_HISTORY, КОМПЬЮТЕРЫ)


def загрузить_файл(имя_файла, пустое_значение):
    if not os.path.exists(имя_файла):
        return пустое_значение
    with open(имя_файла, "r", encoding="utf-8") as f:
        return json.load(f)


def сохранить_файл(имя_файла, данные):
    with open(имя_файла, "w", encoding="utf-8") as f:
        json.dump(данные, f, ensure_ascii=False, indent=4)


def инициализация():
    # Удаляем повреждённые файлы и файлы старого формата (без пароля)
    for файл in [FILE_USERS, FILE_COMPUTERS, FILE_HISTORY]:
        if os.path.exists(файл):
            try:
                with open(файл, "r", encoding="utf-8") as f:
                    данные = json.load(f)
                if файл == FILE_USERS and данные and "пароль" not in list(данные.values())[0]:
                    os.remove(файл)
            except (ValueError, OSError):
                os.remove(файл)

    if not os.path.exists(FILE_COMPUTERS):
        все_пк = {}
        for зона, пк_список in КОМПЬЮТЕРЫ.items():
            for пк in пк_список:
                все_пк[пк] = {"зона": зона, "занят": False, "кто_играет": None,
                              "начало": None, "конец": None}
        сохранить_файл(FILE_COMPUTERS, все_пк)

    if not os.path.exists(FILE_USERS):
        сохранить_файл(FILE_USERS, {})
    if not os.path.exists(FILE_HISTORY):
        сохранить_файл(FILE_HISTORY, [])

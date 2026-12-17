"""Компьютерный клуб: точка входа. Запуск: python main.py"""
import asyncio
import os

from admin import админ_панель
from booking import играть
from clients import вход, пополнить_баланс, регистрация
from config import BANNER
from decorators import обработка_ошибок
from security import создать_админа_если_нет
from sessions import восстановить_сессии
from storage import инициализация
from ui import ввод


@обработка_ошибок
async def личный_кабинет(логин):
    while True:
        print(f"\n--- ЛИЧНЫЙ КАБИНЕТ ({логин}) ---")
        print("1. Пополнить баланс")
        print("2. Забронировать ПК и поиграть")
        print("0. Выйти из аккаунта")
        действие = (await ввод("Выберите: ")).strip()

        if действие == "1":
            await пополнить_баланс(логин)
        elif действие == "2":
            if await играть(логин):
                # Игрок ушёл играть, а меню сразу открывается для следующего клиента.
                print("\nИгрок ушёл играть. Что хотите заказать?")
                return
        elif действие == "0":
            print("Вы вышли из аккаунта.")
            return


async def main():
    инициализация()
    создать_админа_если_нет()
    восстановить_сессии()

    print(BANNER)
    print("       ДОБРО ПОЖАЛОВАТЬ В КОМПЬЮТЕРНЫЙ КЛУБ НОВОГО ПОКОЛЕНИЯ")

    while True:
        print("\nГЛАВНОЕ МЕНЮ:")
        print("1. Регистрация")
        print("2. Вход в аккаунт")
        print("3. Вход для администратора")
        print("0. Выход")
        роль = (await ввод("Выберите действие: ")).strip()

        if роль == "0":
            print("До свидания!")
            break
        elif роль == "1":
            await регистрация()
        elif роль == "2":
            логин = await вход()
            if логин:
                await личный_кабинет(логин)
        elif роль == "3":
            await админ_панель()


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\nВыход.")
        os._exit(0)

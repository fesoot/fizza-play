"""Computer club: entry point. Run with: python main.py"""
import asyncio
import os

from admin import admin_panel
from booking import play
from clients import sign_in, sign_up, top_up_balance
from config import BANNER
from decorators import handle_errors
from security import create_admin_if_missing
from sessions import restore_sessions
from storage import init_storage
from ui import ask


@handle_errors
async def personal_cabinet(login):
    while True:
        print(f"\n--- ЛИЧНЫЙ КАБИНЕТ ({login}) ---")
        print("1. Пополнить баланс")
        print("2. Забронировать ПК и поиграть")
        print("0. Выйти из аккаунта")
        action = (await ask("Выберите: ")).strip()

        if action == "1":
            await top_up_balance(login)
        elif action == "2":
            if await play(login):
                # The player went to play, the menu opens right away for the next client.
                print("\nИгрок ушёл играть. Что хотите заказать?")
                return
        elif action == "0":
            print("Вы вышли из аккаунта.")
            return


async def main():
    init_storage()
    create_admin_if_missing()
    restore_sessions()

    print(BANNER)
    print("       ДОБРО ПОЖАЛОВАТЬ В КОМПЬЮТЕРНЫЙ КЛУБ НОВОГО ПОКОЛЕНИЯ")

    while True:
        print("\nГЛАВНОЕ МЕНЮ:")
        print("1. Регистрация")
        print("2. Вход в аккаунт")
        print("3. Вход для администратора")
        print("0. Выход")
        choice = (await ask("Выберите действие: ")).strip()

        if choice == "0":
            print("До свидания!")
            break
        elif choice == "1":
            await sign_up()
        elif choice == "2":
            login = await sign_in()
            if login:
                await personal_cabinet(login)
        elif choice == "3":
            await admin_panel()


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\nВыход.")
        os._exit(0)

"""Admin panel."""
from booking import show_computers
from config import FILE_HISTORY, FILE_USERS
from decorators import log_call, require_admin_password
from security import change_admin_password
from sessions import end_session
from storage import load_file
from ui import ask


@log_call
@require_admin_password
async def admin_panel():
    while True:
        print("\n=== АДМИН-ПАНЕЛЬ ===")
        print("1. Посмотреть историю")
        print("2. Посмотреть всех клиентов")
        print("3. Завершить сессию (кикнуть игрока)")
        print("4. Сменить пароль админа")
        print("0. Выход")
        choice = (await ask("Выберите пункт: ")).strip()

        if choice == "1":
            history = load_file(FILE_HISTORY, [])
            print("\n=== ИСТОРИЯ ===")
            if not history:
                print("Пока пусто.")
            for record in history:
                print(f"[{record['time']}] {record['player']} на {record['computer']} "
                      f"({record['tariff']}) - {record['amount']} руб. "
                      f"[{record.get('payment', '-')}]")

        elif choice == "2":
            clients = load_file(FILE_USERS, {})
            print("\n=== КЛИЕНТЫ ===")
            if not clients:
                print("Пока никого.")
            for login, info in clients.items():
                print(f"Логин: {login} | Баланс: {info.get('balance', 0)} руб. | "
                      f"Возраст: {info.get('age', 0)} | Потрачено: {info.get('spent', 0)}")

        elif choice == "3":
            show_computers()
            chosen_pc = (await ask("Какой ПК освободить? ")).strip()
            result = end_session(chosen_pc)
            if result is None:
                print("Этот ПК не занят или не существует.")
                continue
            player, hours = result
            print(f"Игрок {player} кикнут. Отыграл примерно {hours} игровых ч.")
            print("ПК освобожден.")

        elif choice == "4":
            new = (await ask("Новый пароль (минимум 4 символа): ")).strip()
            repeat = (await ask("Повторите пароль: ")).strip()
            if len(new) < 4:
                print("Пароль слишком короткий.")
            elif new != repeat:
                print("Пароли не совпали.")
            else:
                change_admin_password(new)
                print("Пароль изменён.")

        elif choice == "0":
            return

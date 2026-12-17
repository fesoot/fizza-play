"""Clients: sign up, sign in, balance."""
from config import FILE_USERS
from decorators import log_call
from payments import pay
from security import hash_password, verify_password
from storage import load_file, save_file
from ui import ask


def get_client(login):
    users = load_file(FILE_USERS, {})
    if login not in users:
        users[login] = {"password": "", "balance": 0, "age": 0, "spent": 0}
        save_file(FILE_USERS, users)

    client = users[login]
    for field in ["password", "balance", "age", "spent"]:
        if field not in client:
            client[field] = "" if field == "password" else 0
    return client


def save_client(login, data):
    users = load_file(FILE_USERS, {})
    users[login] = data
    save_file(FILE_USERS, users)


@log_call
async def sign_up():
    print("\n=== РЕГИСТРАЦИЯ ===")
    login = (await ask("Придумайте логин: ")).strip()
    if not login:
        print("Логин не может быть пустым.")
        return

    users = load_file(FILE_USERS, {})
    if login in users:
        print("Такой логин уже занят.")
        return

    password = (await ask("Придумайте пароль: ")).strip()
    if not password:
        print("Пароль не может быть пустым.")
        return

    users[login] = {"password": hash_password(password), "balance": 0, "age": 0, "spent": 0}
    save_file(FILE_USERS, users)
    print("Регистрация успешна!")


@log_call
async def sign_in():
    print("\n=== ВХОД ===")
    login = (await ask("Логин: ")).strip()
    password = (await ask("Пароль: ")).strip()

    users = load_file(FILE_USERS, {})
    if login not in users:
        print("Пользователь не найден.")
        return None

    stored = users[login].get("password")
    if isinstance(stored, dict):
        is_correct = verify_password(password, stored)
    else:
        is_correct = stored == password  # old format: plain-text password

    if not is_correct:
        print("Неверный пароль.")
        return None

    if not isinstance(stored, dict):  # turn an old plain password into a hash
        users[login]["password"] = hash_password(password)
        save_file(FILE_USERS, users)

    print(f"Добро пожаловать, {login}!")
    return login


@log_call
async def top_up_balance(login):
    client = get_client(login)
    print(f"\nВаш баланс: {client['balance']} руб.")
    try:
        amount = int(await ask("На сколько пополнить? (руб): "))
    except ValueError:
        print("Ошибка: введите число.")
        return
    if amount <= 0:
        print("Ошибка: сумма должна быть больше нуля.")
        return

    method = await pay(amount)
    if method is None:
        print("Пополнение отменено.")
        return

    client = get_client(login)
    client["balance"] += amount
    save_client(login, client)
    print(f"Успех! Новый баланс: {client['balance']} руб.")

"""Accepting payments: card, cash or the client's balance."""
from ui import ask

CARD = "Карта"
CASH = "Наличные"
BALANCE = "Баланс"


async def pay(amount, client=None):
    """Returns CARD, CASH, BALANCE, or None if the payment failed.
    If a client is passed, paying from the balance is offered
    (the calling code deducts the money)."""
    print(f"\nК оплате: {amount} руб.")
    print("Способ оплаты:")
    print("1. Картой")
    print("2. Наличными")
    if client is not None:
        print(f"3. С баланса (у вас {client['balance']} руб.)")
    choice = (await ask("Выберите: ")).strip()

    if choice == "1":
        return await _pay_by_card()
    if choice == "2":
        return await _pay_by_cash(amount)
    if choice == "3" and client is not None:
        if client["balance"] < amount:
            print(f"Отказ: не хватает денег! Баланс: {client['balance']}.")
            return None
        return BALANCE
    print("Ошибка: нет такого способа оплаты.")
    return None


async def _pay_by_card():
    number = (await ask("Номер карты (16 цифр): ")).replace(" ", "")
    if not (number.isdigit() and len(number) == 16):
        print("Ошибка: неверный номер карты.")
        return None
    print(f"Оплата картой **** {number[-4:]} прошла успешно.")
    return CARD


async def _pay_by_cash(amount):
    try:
        given = int(await ask("Сколько внесено наличными? (руб): "))
    except ValueError:
        print("Ошибка: введите число.")
        return None
    if given < amount:
        print(f"Не хватает {amount - given} руб. Оплата отменена.")
        return None
    if given > amount:
        print(f"Сдача: {given - amount} руб.")
    print("Наличные приняты.")
    return CASH

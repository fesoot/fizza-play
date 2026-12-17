"""Booking a PC and starting a game session."""
import time
from datetime import datetime

from clients import get_client, save_client
from config import (FILE_COMPUTERS, FILE_HISTORY, COMPUTERS, TARIFFS,
                    ZONE_MULTIPLIER, SECONDS_PER_HOUR)
from decorators import log_call
from payments import BALANCE, pay
from sessions import start_session
from storage import load_file, save_file
from ui import ask


def show_computers():
    computers = load_file(FILE_COMPUTERS, {})
    print("\n=== КОМПЬЮТЕРЫ ===")
    for zone in COMPUTERS:
        print(f"\n[{zone}]")
        for pc in COMPUTERS[zone]:
            if pc in computers:
                info = computers[pc]
                if info.get("busy"):
                    left = ""
                    if info.get("end"):
                        seconds = max(0, round(info["end"] - time.time()))
                        left = f", осталось {seconds} сек"
                    print(f"  {pc}: ЗАНЯТ (играет: {info.get('player')}{left})")
                else:
                    print(f"  {pc}: СВОБОДЕН")
    print("===================\n")


@log_call
async def play(login):
    """Returns True if a session was started."""
    show_computers()

    chosen_pc = (await ask("Введите название ПК (например, ПК-1): ")).strip()
    computers = load_file(FILE_COMPUTERS, {})
    if chosen_pc not in computers or computers[chosen_pc].get("busy"):
        print("Ошибка: этого ПК нет или он занят.")
        return False

    print("\n=== ТАРИФЫ ===")
    for key, tariff in TARIFFS.items():
        adult = " (18+)" if tariff["adult"] else ""
        demo_seconds = tariff["hours"] * SECONDS_PER_HOUR
        print(f"{key}. {tariff['name']} - {tariff['price']} руб. "
              f"[{tariff['hours']} ч = {demo_seconds} сек в демо]{adult}")

    tariff_choice = (await ask("Выберите тариф (1, 2 или 3): ")).strip()
    if tariff_choice not in TARIFFS:
        print("Ошибка: нет такого тарифа.")
        return False

    tariff = TARIFFS[tariff_choice]
    client = get_client(login)

    if tariff["adult"]:
        if client["age"] == 0:
            try:
                client["age"] = int(await ask("Введите возраст (для ночного тарифа): "))
                save_client(login, client)
            except ValueError:
                print("Ошибка: возраст должен быть числом.")
                return False
        if client["age"] < 18:
            print("Отказ: ночной тариф только для 18+.")
            return False

    zone = computers[chosen_pc]["zone"]
    final_price = int(tariff["price"] * ZONE_MULTIPLIER[zone])
    print(f"\nЗона: {zone}.")

    method = await pay(final_price, client)
    if method is None:
        print("Оплата не прошла. Заказ отменён.")
        return False

    client = get_client(login)
    if method == BALANCE:
        client["balance"] -= final_price
    client["spent"] += final_price
    save_client(login, client)

    start_session(chosen_pc, login, tariff["hours"])

    history = load_file(FILE_HISTORY, [])
    history.append({
        "time": datetime.now().strftime("%d.%m %H:%M"),
        "player": login,
        "computer": chosen_pc,
        "tariff": tariff["name"],
        "amount": final_price,
        "payment": method
    })
    save_file(FILE_HISTORY, history)

    seconds = tariff["hours"] * SECONDS_PER_HOUR
    print(f"\nУдачной игры! Вы играете на {chosen_pc} ({seconds} сек в демо).")
    return True

def create_booking(bookings, sessions):
    """Book one or more seats for a screening."""
    if not sessions:
        print("Нет доступных сеансов. Сначала создайте сеанс.")
        return

    print("\nДоступные сеансы:")
    for item in sessions:
        available = item["capacity"] - item["booked_seats"]
        print(
            f'ID: {item["id"]} | {item["movie_title"]} | '
            f'{item["date"]} {item["time"]} | Свободно: {available}'
        )

    try:
        session_id = int(input("ID сеанса: "))
        session = next(item for item in sessions if item["id"] == session_id)
    except (ValueError, StopIteration):
        print("Сеанс с таким ID не найден.")
        return

    customer = input("Имя клиента: ").strip()
    if not customer:
        print("Имя клиента обязательно.")
        return

    available = session["capacity"] - session["booked_seats"]
    try:
        tickets = int(input("Количество билетов: "))
        if tickets <= 0 or tickets > available:
            raise ValueError
    except ValueError:
        print(f"Введите число от 1 до {available}.")
        return

    booking_id = max((item["id"] for item in bookings), default=0) + 1
    total = tickets * session["price"]
    bookings.append({
        "id": booking_id,
        "session_id": session["id"],
        "movie_title": session["movie_title"],
        "customer": customer,
        "tickets": tickets,
        "total": total,
        "status": "Активна",
    })
    session["booked_seats"] += tickets
    print(f"Бронирование №{booking_id} создано. Сумма: {total:.2f}")


def show_bookings(bookings):
    """Display all bookings."""
    if not bookings:
        print("Бронирований пока нет.")
        return

    print("\n--- БРОНИРОВАНИЯ ---")
    for item in bookings:
        print(
            f'№{item["id"]} | {item["customer"]} | {item["movie_title"]} | '
            f'Билетов: {item["tickets"]} | Сумма: {item["total"]:.2f} | '
            f'Статус: {item["status"]}'
        )


def cancel_booking(bookings, sessions):
    """Cancel an active booking and release its seats."""
    active = [item for item in bookings if item["status"] == "Активна"]
    if not active:
        print("Нет активных бронирований для отмены.")
        return

    show_bookings(active)
    try:
        booking_id = int(input("Номер бронирования для отмены: "))
        booking = next(
            item for item in bookings
            if item["id"] == booking_id and item["status"] == "Активна"
        )
    except (ValueError, StopIteration):
        print("Активное бронирование с таким номером не найдено.")
        return

    session = next(
        (item for item in sessions if item["id"] == booking["session_id"]),
        None,
    )
    if session is not None:
        session["booked_seats"] -= booking["tickets"]

    booking["status"] = "Отменена"
    print(f"Бронирование №{booking_id} отменено.")

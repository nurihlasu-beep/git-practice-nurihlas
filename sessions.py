def create_session(sessions, movies, halls):
    """Create a screening session for an existing movie and hall."""
    if not movies:
        print("Сначала добавьте фильм.")
        return
    if not halls:
        print("Сначала добавьте зал.")
        return

    print("\nДоступные фильмы:")
    for movie in movies:
        print(f'{movie["id"]}. {movie["title"]}')

    try:
        movie_id = int(input("ID фильма: "))
        movie = next(item for item in movies if item["id"] == movie_id)
    except (ValueError, StopIteration):
        print("Фильм с таким ID не найден.")
        return

    print("\nДоступные залы:")
    for hall in halls:
        print(f'{hall["id"]}. {hall["name"]} ({hall["capacity"]} мест)')

    try:
        hall_id = int(input("ID зала: "))
        hall = next(item for item in halls if item["id"] == hall_id)
    except (ValueError, StopIteration):
        print("Зал с таким ID не найден.")
        return

    date = input("Дата (ДД.ММ.ГГГГ): ").strip()
    time = input("Время (ЧЧ:ММ): ").strip()
    if not date or not time:
        print("Дата и время обязательны.")
        return

    try:
        price = float(input("Цена билета: "))
        if price <= 0:
            raise ValueError
    except ValueError:
        print("Цена должна быть положительным числом.")
        return

    session_id = max((item["id"] for item in sessions), default=0) + 1
    sessions.append({
        "id": session_id,
        "movie_id": movie["id"],
        "movie_title": movie["title"],
        "hall_id": hall["id"],
        "hall_name": hall["name"],
        "capacity": hall["capacity"],
        "date": date,
        "time": time,
        "price": price,
        "booked_seats": 0,
    })
    print(f"Сеанс создан. ID: {session_id}")


def show_schedule(sessions):
    """Display the screening schedule and remaining seats."""
    if not sessions:
        print("Расписание пока пусто.")
        return

    print("\n--- РАСПИСАНИЕ ---")
    for item in sessions:
        available = item["capacity"] - item["booked_seats"]
        print(
            f'ID: {item["id"]} | {item["movie_title"]} | '
            f'{item["date"]} {item["time"]} | Зал: {item["hall_name"]} | '
            f'Цена: {item["price"]:.2f} | Свободно мест: {available}'
        )

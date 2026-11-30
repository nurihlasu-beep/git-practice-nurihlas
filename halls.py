def add_hall(halls):
    """Create a cinema hall."""
    name = input("Название/номер зала: ").strip()
    if not name:
        print("Название зала не может быть пустым.")
        return

    try:
        capacity = int(input("Количество мест: "))
        if capacity <= 0:
            raise ValueError
    except ValueError:
        print("Количество мест должно быть положительным числом.")
        return

    hall_id = max((hall["id"] for hall in halls), default=0) + 1
    halls.append({"id": hall_id, "name": name, "capacity": capacity})
    print(f"Зал добавлен. ID: {hall_id}")


def show_halls(halls):
    """Print all cinema halls."""
    if not halls:
        print("Залы пока не добавлены.")
        return

    print("\n--- ЗАЛЫ ---")
    for hall in halls:
        print(f'ID: {hall["id"]} | {hall["name"]} | Мест: {hall["capacity"]}')

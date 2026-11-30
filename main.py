from movies import add_movie, show_movies
from halls import add_hall, show_halls
from sessions import create_session, show_schedule
from bookings import create_booking, show_bookings, cancel_booking


def print_menu():
    print("\n========== CINEMA MANAGEMENT ==========")
    print("1. Добавить фильм")
    print("2. Показать фильмы")
    print("3. Добавить зал")
    print("4. Показать залы")
    print("5. Создать сеанс")
    print("6. Показать расписание")
    print("7. Забронировать билеты")
    print("8. Показать бронирования")
    print("9. Отменить бронирование")
    print("0. Выход")


def main():
    # Shared in-memory data used by the project modules.
    movies = []
    halls = []
    sessions = []
    bookings = []

    actions = {
        "1": lambda: add_movie(movies),
        "2": lambda: show_movies(movies),
        "3": lambda: add_hall(halls),
        "4": lambda: show_halls(halls),
        "5": lambda: create_session(sessions, movies, halls),
        "6": lambda: show_schedule(sessions),
        "7": lambda: create_booking(bookings, sessions),
        "8": lambda: show_bookings(bookings),
        "9": lambda: cancel_booking(bookings, sessions),
    }

    while True:
        print_menu()
        choice = input("Выберите действие: ").strip()

        if choice == "0":
            print("Спасибо за использование Cinema Management!")
            break

        action = actions.get(choice)
        if action is None:
            print("Неверный пункт меню. Попробуйте ещё раз.")
            continue

        try:
            action()
        except (EOFError, KeyboardInterrupt):
            print("\nРабота программы завершена.")
            break


if __name__ == "__main__":
    main()

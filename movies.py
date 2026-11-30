def add_movie(movies):
    """Add a movie to the shared movie list."""
    title = input("Название фильма: ").strip()
    if not title:
        print("Название не может быть пустым.")
        return

    genre = input("Жанр: ").strip() or "Не указан"
    try:
        duration = int(input("Продолжительность (минуты): "))
        if duration <= 0:
            raise ValueError
    except ValueError:
        print("Продолжительность должна быть положительным числом.")
        return

    movie_id = max((movie["id"] for movie in movies), default=0) + 1
    movies.append({
        "id": movie_id,
        "title": title,
        "genre": genre,
        "duration": duration,
    })
    print(f"Фильм добавлен. ID: {movie_id}")


def show_movies(movies):
    """Print all movies."""
    if not movies:
        print("Список фильмов пока пуст.")
        return

    print("\n--- ФИЛЬМЫ ---")
    for movie in movies:
        print(
            f'ID: {movie["id"]} | {movie["title"]} | '
            f'{movie["genre"]} | {movie["duration"]} мин.'
        )

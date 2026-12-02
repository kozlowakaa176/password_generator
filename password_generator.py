import random
import string


def generate_password(length=12):
    """Генерирует случайный пароль заданной длины.

    Пароль содержит минимум одну заглавную букву, одну строчную,
    одну цифру и один специальный символ.

    Args:
        length (int): Длина пароля (по умолчанию 12).

    Returns:
        str: Сгенерированный пароль.

    Пример использования:
        >>> print(generate_password(16))
    """
    if length < 4:
        raise ValueError("Длина пароля должна быть не меньше 4 символов")

    # Гарантируем минимум по одному символу каждого типа
    password_chars = [
        random.choice(string.ascii_uppercase),
        random.choice(string.ascii_lowercase),
        random.choice(string.digits),
        random.choice(string.punctuation),
    ]

    # Остальные символы выбираем из всех типов вперемешку
    all_chars = string.ascii_letters + string.digits + string.punctuation
    password_chars += random.choices(all_chars, k=length - 4)

    random.shuffle(password_chars)
    return "".join(password_chars)


if __name__ == "__main__":
    print("Пример пароля:", generate_password(12))
    print("Ещё пример:", generate_password(16))

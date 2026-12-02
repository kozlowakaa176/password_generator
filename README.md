# Генератор паролей

Простой скрипт на Python для генерации надёжных случайных паролей.

## Требования

- Python 3.8 или выше

## Установка

1. Склонируйте репозиторий:

    ```
    git clone <URL_репозитория>
    ```

2. Перейдите в папку проекта:

    ```
    cd password_generator
    ```

## Использование

Запустите скрипт из папки проекта:

    ```
    python password_generator.py
    ```

Или импортируйте функцию в своём коде:

    ```
    from password_generator import generate_password

    print(generate_password(16))
    ```

## Запуск тестов

    ```
    python -m unittest test_password_generator.py
    ```

## Лицензия

Учебный проект.

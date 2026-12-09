# Функция для вывода названий всех книг
def book_list_view(books):
    if not isinstance(books, dict):
        print("Ошибка: данные должны быть словарём.")
        return
        
    if not books:
        print("В библиотеке нет книг.")
        return

    print("Список книг в библиотеке:")
    for title in books:
        print(title)


# Создаем словарь библиотеки
library = {
    "Страна чудес без тормозов и Конец Света": {
        "author": "Харуки Мураками",
        "year": 1985,
        "status": "в наличии"
    },
    "Кафка на пляже": {
        "author": "Харуки Мураками",
        "year": 2002,
        "status": "в наличии"
    },
    "Человек, который смеется": {
        "author": "Виктор Гюго",
        "year": 1869,
        "status": "в наличии"
    },
    "Двенадцать стульев": {
        "author": "Илья Ильф, Евгений Петров",
        "year": 1928,
        "status": "в наличии"
    },
    "Прощай, оружие!": {
        "author": "Эрнест Хемингуэй",
        "year": 1929,
        "status": "выдана"
    }
}

book_list_view(library)
empty_library = {}
book_list_view(empty_library)

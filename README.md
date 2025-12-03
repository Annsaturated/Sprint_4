Тесты для класса BooksCollector

Этот проект содержит автоматизированные тесты для класса BooksCollector, который представляет собой систему управления коллекцией книг с жанрами и избранными книгами.

Структура проекта
Sprint_4/
├── main.py              # Класс BooksCollector
├── tests.py             # Тесты для класса BooksCollector
└── README.md            # Документация

Класс BooksCollector предоставляет следующие методы:

add_new_book(name) - добавление новой книги

set_book_genre(name, genre) - установка жанра для книги

get_book_genre(name) - получение жанра книги по имени

get_books_with_specific_genre(genre) - получение списка книг определенного жанра

get_books_genre() - получение словаря всех книг с жанрами

get_books_for_children() - получение книг, подходящих для детей

add_book_in_favorites(name) - добавление книги в избранное

delete_book_from_favorites(name) - удаление книги из избранного

get_list_of_favorites_books() - получение списка избранных книг

Для запуска тестов требуется:

Python 3.8+

pytest

Описание тестов
1. Тестирование добавления книг
test_name_book_one_symbol_add_new_book - проверка добавления книги с названием из одного символа

Проверяет, что книга успешно добавляется в коллекцию

2. Тестирование установки жанров
test_set_book_new_genre_parametrized - параметризованный тест установки жанров для книг

Проверяет корректность установки жанров "Фантастика", "Ужасы", "Детективы"

test_get_book_genre_by_name - проверка получения жанра книги по имени

3. Тестирование работы с жанрами
test_get_books_with_genre_parametrized - параметризованный тест получения книг по жанру

Проверяет фильтрацию книг по жанрам "Фантастика", "Ужасы", "Комедии"

test_dict_get_books_genre - проверка получения всего словаря книг с жанрами

4. Тестирование фильтрации книг для детей
test_get_books_for_children_with_age_restricted_books - проверка фильтрации книг по возрастным ограничениям

Проверяет, что книги с жанрами "Ужасы" и "Детективы" не попадают в список для детей

5. Тестирование работы с избранным
test_add_book_in_favorites_success - проверка успешного добавления книги в избранное

test_delete_book_from_favorites - проверка удаления книги из избранного

test_return_type_always_list_get_list_of_favorites_book - проверка типа возвращаемого значения списка избранных книг

Результаты тестирования
При успешном выполнении всех тестов вы увидите:

text
collected 13 items

tests.py::TestBooksCollector::test_name_book_one_symbol_add_new_book PASSED [7%]
tests.py::TestBooksCollector::test_set_book_new_genre_parametrized[Война и мир-Фантастика-Фантастика] PASSED [15%]
tests.py::TestBooksCollector::test_set_book_new_genre_parametrized[1984-Ужасы-Ужасы] PASSED [23%]
tests.py::TestBooksCollector::test_set_book_new_genre_parametrized[Мастер и Маргарита-Детективы-Детективы] PASSED [30%]
tests.py::TestBooksCollector::test_get_book_genre_by_name PASSED [38%]
tests.py::TestBooksCollector::test_get_books_with_genre_parametrized[test_data0-Фантастика-expected_books0] PASSED [46%]
tests.py::TestBooksCollector::test_get_books_with_genre_parametrized[test_data1-Ужасы-expected_books1] PASSED [53%]
tests.py::TestBooksCollector::test_get_books_with_genre_parametrized[test_data2-Комедии-expected_books2] PASSED [61%]
tests.py::TestBooksCollector::test_dict_get_books_genre PASSED [69%]
tests.py::TestBooksCollector::test_get_books_for_children_with_age_restricted_books PASSED [76%]
tests.py::TestBooksCollector::test_add_book_in_favorites_success PASSED [84%]
tests.py::TestBooksCollector::test_delete_book_from_favorites PASSED [92%]
tests.py::TestBooksCollector::test_return_type_always_list_get_list_of_favorites_book PASSED [100%]

======================= 13 passed in 0.05s ========================

Примечания
Все тесты независимы и не зависят от порядка выполнения

Параметризованные тесты позволяют проверить несколько сценариев одним тестом

Тесты покрывают основные сценарии использования класса BooksCollector

Для проверки крайних случаев используются книги с одним символом в названии
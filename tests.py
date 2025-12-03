from main import BooksCollector
import pytest


class TestBooksCollector:

    # проверям длину названия книги - 1 символ
    def test_name_book_one_symbol_add_new_book(self):
        collector = BooksCollector()
        # добавляем книгу с 1 символом в наименовании
        collector.add_new_book('О')

        # проверяем, что словарь содержит 1 элемент
        assert len(collector.books_genre) == 1
    
        # проверяем, что именно книга 'О' была добавлена
        assert 'О' in collector.books_genre
    

    # проверям установление жанра книге
    @pytest.mark.parametrize("book_name, genre, expected_result", [
    ("Война и мир", "Фантастика", "Фантастика"),
    ("1984", "Ужасы", "Ужасы"),
    ("Мастер и Маргарита", "Детективы", "Детективы"),
])
    def test_set_book_new_genre_parametrized(self, book_name, genre, expected_result):
        collector = BooksCollector()
    
        collector.add_new_book(book_name)
        collector.set_book_genre(book_name, genre)

        assert collector.books_genre[book_name] == expected_result

    # проверяем получение жанра книги по её имени
    def test_get_book_genre_by_name(self):
        collector = BooksCollector()

        collector.add_new_book('Двенадцать стульев')
        collector.set_book_genre('Двенадцать стульев', 'Комедии')

        assert collector.books_genre['Двенадцать стульев'] == 'Комедии'

    # проверяем отображение списка книг с определённым жанром
    @pytest.mark.parametrize('test_data, genre, expected_books', [
    (
        [('Война и мир', 'Фантастика'), ('1984', 'Фантастика'), ('Сияние', 'Ужасы')],
        'Фантастика',
        ['Война и мир', '1984']
    ),
    (
        [('Война и мир', 'Фантастика'), ('1984', 'Фантастика'), ('Сияние', 'Ужасы')],
        'Ужасы',
        ['Сияние']
    ),
    (
        [('Война и мир', 'Фантастика'), ('1984', 'Фантастика'), ('Сияние', 'Ужасы')],
        'Комедии',
        []
    ),
])
    
    def test_get_books_with_genre_parametrized(self, test_data, genre, expected_books):
        collector = BooksCollector()
    
        for book_name, book_genre in test_data:
            collector.add_new_book(book_name)
            collector.set_book_genre(book_name, book_genre)
    
        result = collector.get_books_with_specific_genre(genre)
        assert sorted(result) == sorted(expected_books)

    
    # проверяем получение словаря books_genre
    def test_dict_get_books_genre(self):
        collector = BooksCollector()

        collector.add_new_book('Властелин колец')
        collector.set_book_genre('Властелин колец', 'Фантастика')

        assert collector.books_genre == {'Властелин колец': 'Фантастика'}

    # проверяем сортировку книг по возрастному ограничению
    def test_get_books_for_children_with_age_restricted_books(self):
        collector = BooksCollector()

        collector.books_genre = {
            'Гарри Поттер и ужасающий питон': 'Фантастика',
            'Звонок': 'Ужасы',  # возрастное ограничение
            'Снеговик': 'Детективы',  # возрастное ограничение
            'Планета сокровищ': 'Мультфильмы'
        }
        result = collector.get_books_for_children()
        expected = ['Гарри Поттер и ужасающий питон', 'Планета сокровищ']
        assert sorted(result) == sorted(expected)

    # проверяем успешное добавление книги в избранное
    def test_add_book_in_favorites_success(self):
        collector = BooksCollector()
        
        collector.books_genre = {'Планета сокровищ': 'Мультфильмы'}
        
        # убедимся, что книга есть в books_genre
        assert 'Планета сокровищ' in collector.books_genre
        
        collector.add_book_in_favorites('Планета сокровищ')
        
        assert 'Планета сокровищ' in collector.favorites
        assert len(collector.favorites) == 1

    # проверяем, что книга успешно удалена из избранного

    def test_delete_book_from_favorites(self):
        collector = BooksCollector()
        
        collector.books_genre = {'HunterxHunter': 'Фантастика'}

        collector.add_book_in_favorites('HunterxHunter')

        assert 'HunterxHunter' in collector.favorites
        list_length = len(collector.favorites)
        
        collector.delete_book_from_favorites('HunterxHunter')
        
        assert 'HunterxHunter' not in collector.favorites
        assert len(collector.favorites) == list_length - 1

    # проверяем, что всегда возвращается список
    def test_return_type_always_list_get_list_of_favorites_book(self):
        collector = BooksCollector()
        
        # проверяем для пустого списка
        result = collector.get_list_of_favorites_books()
        assert isinstance(result, list)

        # проверяем для непустого списка
        collector.favorites = ['Капитал']
        result1 = collector.get_list_of_favorites_books()
        assert isinstance(result1, list)
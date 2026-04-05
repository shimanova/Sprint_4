import pytest
from main import BooksCollector


class TestBooksCollector:

    # ==================== ФИКСТУРА ====================
    @pytest.fixture
    def collector(self):
        """Фикстура для создания нового экземпляра BooksCollector"""
        return BooksCollector()

    # ==================== ТЕСТЫ ДЛЯ add_new_book ====================

    def test_add_new_book_add_two_books(self, collector):
        collector.add_new_book('Гордость и предубеждение и зомби')
        collector.add_new_book('Что делать, если ваш кот хочет вас убить')
        assert len(collector.get_books_genre()) == 2

    @pytest.mark.parametrize('name', [
        'Война и мир',
        'А' * 40,
        'Книга с пробелами и символами !@#$%'
    ])
    def test_add_new_book_valid_name(self, collector, name):
        collector.add_new_book(name)
        assert name in collector.books_genre
        assert collector.books_genre[name] == ''

    @pytest.mark.parametrize('invalid_name', [
        '',
        'А' * 41,
        None
    ])
    def test_add_new_book_invalid_name(self, collector, invalid_name):
        initial_length = len(collector.books_genre)
        collector.add_new_book(invalid_name)
        assert len(collector.books_genre) == initial_length

    def test_add_new_book_duplicate(self, collector):
        collector.add_new_book('Дубровский')
        collector.add_new_book('Дубровский')
        assert len(collector.books_genre) == 1

    # ==================== ТЕСТЫ ДЛЯ set_book_genre ====================

    @pytest.mark.parametrize('genre', ['Фантастика', 'Ужасы', 'Детективы', 'Мультфильмы', 'Комедии'])
    def test_set_book_genre_valid_genre(self, collector, genre):
        collector.add_new_book('Книга')
        collector.set_book_genre('Книга', genre)
        assert collector.get_book_genre('Книга') == genre

    def test_set_book_genre_nonexistent_book(self, collector):
        collector.set_book_genre('Несуществующая книга', 'Фантастика')
        assert collector.get_book_genre('Несуществующая книга') is None

    def test_set_book_genre_invalid_genre(self, collector):
        collector.add_new_book('Книга')
        collector.set_book_genre('Книга', 'Роман')
        assert collector.get_book_genre('Книга') == ''

    # ==================== ТЕСТЫ ДЛЯ get_book_genre ====================

    def test_get_book_genre_exists(self, collector):
        collector.add_new_book('Книга')
        collector.set_book_genre('Книга', 'Комедии')
        assert collector.get_book_genre('Книга') == 'Комедии'

    def test_get_book_genre_not_exists(self, collector):
        assert collector.get_book_genre('Отсутствует') is None

    # ==================== ТЕСТЫ ДЛЯ get_books_with_specific_genre ====================

    @pytest.mark.parametrize('genre, expected_books', [
        ('Фантастика', ['Книга1', 'Книга2']),
        ('Ужасы', ['Книга3']),
        ('Детективы', []),
        ('Несуществующий', [])
    ])
    def test_get_books_with_specific_genre(self, collector, genre, expected_books):
        collector.add_new_book('Книга1')
        collector.add_new_book('Книга2')
        collector.add_new_book('Книга3')
        collector.set_book_genre('Книга1', 'Фантастика')
        collector.set_book_genre('Книга2', 'Фантастика')
        collector.set_book_genre('Книга3', 'Ужасы')

        result = collector.get_books_with_specific_genre(genre)
        assert result == expected_books

    # ==================== ТЕСТЫ ДЛЯ get_books_genre ====================

    def test_get_books_genre_not_empty(self, collector):
        collector.add_new_book('Книга1')
        collector.add_new_book('Книга2')
        assert len(collector.get_books_genre()) == 2

    def test_get_books_genre_empty(self, collector):
        assert collector.get_books_genre() == {}

    # ==================== ТЕСТЫ ДЛЯ get_books_for_children ====================

    def test_get_books_for_children_excludes_age_rating(self, collector):
        collector.add_new_book('Детская книга')
        collector.add_new_book('Страшная книга')
        collector.set_book_genre('Детская книга', 'Комедии')
        collector.set_book_genre('Страшная книга', 'Ужасы')

        children_books = collector.get_books_for_children()
        assert 'Детская книга' in children_books
        assert 'Страшная книга' not in children_books

    def test_get_books_for_children_empty(self, collector):
        assert collector.get_books_for_children() == []

    def test_get_books_for_children_ignores_books_without_genre(self, collector):
        collector.add_new_book('Без жанра')
        assert collector.get_books_for_children() == []

    # ==================== ТЕСТЫ ДЛЯ add_book_in_favorites ====================

    def test_add_book_in_favorites(self, collector):
        collector.add_new_book('Книга')
        collector.add_book_in_favorites('Книга')
        assert 'Книга' in collector.get_list_of_favorites_books()

    def test_add_book_in_favorites_duplicate(self, collector):
        collector.add_new_book('Книга')
        collector.add_book_in_favorites('Книга')
        collector.add_book_in_favorites('Книга')
        assert len(collector.get_list_of_favorites_books()) == 1

    def test_add_book_in_favorites_not_in_books(self, collector):
        collector.add_book_in_favorites('Несуществующая')
        assert collector.get_list_of_favorites_books() == []

    # ==================== ТЕСТЫ ДЛЯ delete_book_from_favorites ====================

    def test_delete_book_from_favorites(self, collector):
        collector.add_new_book('Книга')
        collector.add_book_in_favorites('Книга')
        collector.delete_book_from_favorites('Книга')
        assert collector.get_list_of_favorites_books() == []

    def test_delete_book_from_favorites_not_in_list(self, collector):
        collector.add_new_book('Книга')
        collector.add_book_in_favorites('Книга')
        collector.delete_book_from_favorites('Другая книга')
        assert len(collector.get_list_of_favorites_books()) == 1

    # ==================== ТЕСТЫ ДЛЯ get_list_of_favorites_books ====================

    def test_get_list_of_favorites_books_empty(self, collector):
        assert collector.get_list_of_favorites_books() == []

    def test_get_list_of_favorites_books_multiple(self, collector):
        collector.add_new_book('Книга1')
        collector.add_new_book('Книга2')
        collector.add_book_in_favorites('Книга1')
        collector.add_book_in_favorites('Книга2')

        favorites = collector.get_list_of_favorites_books()
        assert favorites == ['Книга1', 'Книга2']

    # ==================== КОМПЛЕКСНЫЙ ТЕСТ ====================

    def test_full_workflow(self, collector):
        """Полный сценарий работы с классом"""
        collector.add_new_book('1984')
        collector.add_new_book('451 градус по Фаренгейту')

        collector.set_book_genre('1984', 'Фантастика')
        collector.set_book_genre('451 градус по Фаренгейту', 'Детективы')

        collector.add_book_in_favorites('1984')
        collector.add_book_in_favorites('451 градус по Фаренгейту')
        assert len(collector.get_list_of_favorites_books()) == 2

        children_books = collector.get_books_for_children()
        assert '1984' in children_books
        assert '451 градус по Фаренгейту' not in children_books

        collector.delete_book_from_favorites('1984')
        assert len(collector.get_list_of_favorites_books()) == 1
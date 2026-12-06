import pytest
from main import BooksCollector

@pytest.fixture
def collector():
    return BooksCollector()

@pytest.mark.parametrize("book_name", ["Гарри Поттер", "Властелин колец"])
def test_add_new_book_valid_length(collector, book_name):
    collector.add_new_book(book_name)
    assert book_name in collector.books_genre
    assert collector.books_genre[book_name] == ''

def test_add_new_book_exceed_length(collector):
    long_name = "а" * 41
    collector.add_new_book(long_name)
    assert long_name not in collector.books_genre

def test_add_new_book_duplicate(collector):
    book_name = "Хоббит"
    collector.add_new_book(book_name)
    collector.add_new_book(book_name)
    assert list(collector.books_genre.keys()).count(book_name) == 1

def test_add_new_book_empty(collector):
    collector.add_new_book("")
    assert "" not in collector.books_genre

@pytest.mark.parametrize("book_name, genre", [
    ("Книга 1", "Фантастика"),
    ("Книга 2", "Ужасы"),
    ("Книга 3", "Детективы"),
    ("Книга 4", "Мультфильмы"),
    ("Книга 5", "Комедии")
])
def test_set_book_genre_valid(collector, book_name, genre):
    collector.add_new_book(book_name)
    collector.set_book_genre(book_name, genre)
    assert collector.books_genre[book_name] == genre

def test_set_book_genre_invalid_genre(collector):
    book_name = "Книга"
    collector.add_new_book(book_name)
    collector.set_book_genre(book_name, "Несуществующий жанр")
    assert collector.books_genre[book_name] == ''

def test_set_book_genre_book_not_exist(collector):
    collector.set_book_genre("Нет такой книги", "Фантастика")
    assert "Нет такой книги" not in collector.books_genre

def test_get_book_genre(collector):
    book_name = "Ведьмак"
    genre = "Фантастика"
    collector.add_new_book(book_name)
    collector.set_book_genre(book_name, genre) 
    assert collector.get_book_genre(book_name) == genre

def test_get_book_genre_not_exist(collector):
    assert collector.get_book_genre("Нет такой") is None

def test_get_books_with_specific_genre(collector):
    collector.add_new_book("Дюна")
    collector.set_book_genre("Дюна", "Фантастика")
    collector.add_new_book("Оно")
    collector.set_book_genre("Оно", "Ужасы")
    assert collector.get_books_with_specific_genre("Фантастика") == ["Дюна"]
    assert collector.get_books_with_specific_genre("Комедии") == []

def test_get_books_for_children(collector):
    collector.add_new_book("Король Лев")
    collector.set_book_genre("Король Лев", "Мультфильмы")
    collector.add_new_book("Сияние")
    collector.set_book_genre("Сияние", "Ужасы")
    children_books = collector.get_books_for_children()
    assert "Король Лев" in children_books
    assert "Сияние" not in children_books

def test_add_book_in_favorites(collector):
    book_name = "Шерлок Холмс"
    collector.add_new_book(book_name)
    collector.add_book_in_favorites(book_name)
    assert book_name in collector.favorites

def test_add_book_in_favorites_not_in_library(collector):
    collector.add_book_in_favorites("Книга-призрак")
    assert "Книга-призрак" not in collector.favorites

def test_add_book_in_favorites_duplicate(collector):
    book_name = "Шерлок Холмс"
    collector.add_new_book(book_name)
    collector.add_book_in_favorites(book_name)
    collector.add_book_in_favorites(book_name)
    assert collector.favorites.count(book_name) == 1

def test_delete_book_from_favorites(collector):
    book_name = "Шерлок Холмс"
    collector.add_new_book(book_name)
    collector.add_book_in_favorites(book_name)
    collector.delete_book_from_favorites(book_name)
    assert book_name not in collector.favorites

def test_get_list_of_favorites_books(collector):
    collector.add_new_book("Книга 1")
    collector.add_new_book("Книга 2")
    collector.add_book_in_favorites("Книга 1")
    collector.add_book_in_favorites("Книга 2")
    assert collector.get_list_of_favorites_books() == ["Книга 1", "Книга 2"]

def test_get_books_genre(collector):
    collector.add_new_book("Книга")
    assert isinstance(collector.get_books_genre(), dict)
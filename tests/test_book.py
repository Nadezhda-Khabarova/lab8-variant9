import pytest

from book_catalog import Book


def test_title_getter_and_normalization():
    assert Book("  Книга  ", "Автор").title == "Книга"


def test_setter_updates_description():
    book = Book("Старое", "Автор")
    book.title = "Новое"
    assert book.description == "Автор: Новое"


@pytest.mark.parametrize("value", ["", " ", "\n\t"])
def test_empty_title_rejected_without_changing_book(value):
    book = Book("Книга", "Автор")
    with pytest.raises(ValueError):
        book.title = value
    assert book.title == "Книга"


@pytest.mark.parametrize("value", [None, 42, []])
def test_non_string_rejected(value):
    with pytest.raises(TypeError):
        Book(value, "Автор")


def test_description_read_only():
    book = Book("Книга", "Автор")
    with pytest.raises(AttributeError):
        book.description = "Подмена"

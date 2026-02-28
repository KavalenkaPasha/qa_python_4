import pytest


# класс TestBooksCollector объединяет набор тестов, которыми мы покрываем наше приложение BooksCollector
# обязательно указывать префикс Test
class TestBooksCollector:

    # пример теста:
    # обязательно указывать префикс test_
    # дальше идет название метода, который тестируем add_new_book_
    # затем, что тестируем add_two_books - добавление двух книг
    def test_add_new_book_add_two_books(self, collector):

        # добавляем две книги
        collector.add_new_book("Гордость и предубеждение и зомби")
        collector.add_new_book("Что делать, если ваш кот хочет вас убить")

        # проверяем, что добавилось именно две
        # словарь books_rating, который нам возвращает метод get_books_rating, имеет длину 2
        assert len(collector.get_books_genre()) == 2

    # напиши свои тесты ниже
    # чтобы тесты были независимыми в каждом из них создавай отдельный экземпляр класса BooksCollector()
    def test_get_books_genre_empty_after_init(self, collector):
        assert collector.get_books_genre() == {}

    def test_get_books_genre_returns_updated_dictionary(self, collector):
        collector.add_new_book("Test1")
        books = collector.get_books_genre()
        assert books == {"Test1": ""}

    @pytest.mark.parametrize(
        "name, should_be_added",
        [
            ("", False),
            ("A" * 40, True),
            ("A" * 41, False),
        ],
    )
    def test_add_new_book_validates_name_length(self, collector, name, should_be_added):
        collector.add_new_book(name)

        books = collector.get_books_genre()

        assert (name in books) == should_be_added

        if should_be_added:
            assert books[name] == ""

    def test_add_new_book_does_not_add_duplicates(self, collector):
        collector.add_new_book("Гордость и предубеждение и зомби")
        collector.add_new_book("Гордость и предубеждение и зомби")
        assert len(collector.get_books_genre()) == 1

    @pytest.mark.parametrize(
        "name, genre, expected_genre, book_exists",
        [
            ("Test", "Фантастика", "Фантастика", True),
            ("Test", "Роман", "", True),
            ("Ghost", "Фантастика", None, False),
        ],
    )
    def test_set_book_genre(self, collector, name, genre, expected_genre, book_exists):
        if book_exists:
            collector.add_new_book(name)
        collector.set_book_genre(name, genre)
        assert collector.get_book_genre(name) == expected_genre

    def test_get_book_genre_returns_correct_genre(self, collector):
        collector.add_new_book("Test")
        collector.set_book_genre("Test", "Фантастика")
        assert collector.get_book_genre("Test") == "Фантастика"

    def test_get_book_genre_genre_is_none(self, collector):
        assert collector.get_book_genre("Ghost") is None

    def test_get_books_with_specific_genre_returns_books_when_genre_exists(
        self, collector
    ):
        collector.add_new_book("Test1")
        collector.set_book_genre("Test1", "Фантастика")
        collector.add_new_book("Test2")
        collector.set_book_genre("Test2", "Фантастика")
        collector.add_new_book("Test3")
        collector.set_book_genre("Test3", "Ужасы")
        result = collector.get_books_with_specific_genre("Фантастика")
        assert len(result) == 2
        assert "Test1" in result
        assert "Test2" in result

    def test_get_books_with_specific_genre_returns_empty_when_genre_not_found(
        self, collector
    ):
        collector.add_new_book("Test1")
        collector.set_book_genre("Test1", "Комедии")
        collector.add_new_book("Test2")
        collector.set_book_genre("Test2", "Комедии")
        collector.add_new_book("Test3")
        collector.set_book_genre("Test3", "Ужасы")
        result = collector.get_books_with_specific_genre("Фантастика")
        assert len(result) == 0

    @pytest.mark.parametrize(
        "genre, should_be_in_list",
        [
            ("Фантастика", True),
            ("Комедии", True),
            ("Ужасы", False),
            ("Детективы", False),
        ],
    )
    def test_get_books_for_children_filters_by_age_rating(
        self, collector, genre, should_be_in_list
    ):
        name = "TestBook"
        collector.add_new_book(name)
        collector.set_book_genre(name, genre)

        result = collector.get_books_for_children()

        assert (name in result) == should_be_in_list

    def test_add_book_in_favorites_adds_existing_book(self, collector):
        collector.add_new_book("Test1")
        collector.add_book_in_favorites("Test1")
        assert "Test1" in collector.get_list_of_favorites_books()

    def test_add_book_in_favorites_adds_not_existing_book(self, collector):
        collector.add_book_in_favorites("Test1")
        assert "Test1" not in collector.get_list_of_favorites_books()

    def test_add_book_in_favorites_does_not_add_duplicates(self, collector):
        collector.add_new_book("Test1")
        collector.add_book_in_favorites("Test1")
        collector.add_book_in_favorites("Test1")
        assert len(collector.get_list_of_favorites_books()) == 1

    def test_delete_book_from_favorites_removes_existing_book(self, collector):
        collector.add_new_book("Test1")
        collector.add_book_in_favorites("Test1")
        collector.delete_book_from_favorites("Test1")
        assert "Test1" not in collector.get_list_of_favorites_books()

    def test_delete_book_from_favorites_removes_not_existing_book(self, collector):
        collector.add_new_book("Test1")
        collector.add_book_in_favorites("Test1")
        count = len(collector.get_list_of_favorites_books())
        collector.delete_book_from_favorites("Test2")
        assert len(collector.get_list_of_favorites_books()) == count

    def test_get_list_of_favorites_books_returns_empty_list(self, collector):
        assert collector.get_list_of_favorites_books() == []

    def test_get_list_of_favorites_books_returns_list_of_favorite_book(self, collector):
        name = "Test1"
        collector.add_new_book(name)
        collector.add_book_in_favorites(name)
        assert name in collector.get_list_of_favorites_books()

import pytest
from selenium.webdriver.remote.webdriver import WebDriver

from pages.product_page import ProductPage
from pages.search_page import SearchPage


@pytest.mark.ui
class TestSearchUI:
    """UI-тесты поиска."""

    def test_search_by_title(self, driver: WebDriver) -> None:
        """UI-01: Поиск по названию возвращает результаты."""
        page = SearchPage(driver).open_search()
        page.search("Три товарища")
        cards = page.get_product_cards()
        assert len(cards) > 0, "Поиск не вернул ни одной карточки"

    def test_search_by_author(self, driver: WebDriver) -> None:
        """UI-02: Поиск по автору возвращает результаты."""
        page = SearchPage(driver).open_search()
        page.search("Ремарк")
        cards = page.get_product_cards()
        assert len(cards) > 0, "Поиск по автору не вернул результатов"

    def test_search_nonexistent_book(self, driver: WebDriver) -> None:
        """UI-03: Поиск несуществующей книги показывает пустой результат."""
        page = SearchPage(driver).open_search()
        page.search("ывапролджэ1234567890")
        assert page.is_empty_message_visible() or len(page.get_product_cards()) == 0


@pytest.mark.ui
class TestProductUI:
    """UI-тесты карточки товара."""

    def test_add_to_cart_button_visible(self, driver: WebDriver) -> None:
        """UI-04: Кнопка «В корзину» видна на карточке товара."""
        page = ProductPage(driver).open_product(
            "https://www.chitai-gorod.ru/product/tri-tovarishcha-2666861"
        )
        assert page.is_add_to_cart_button_visible()
        "Кнопка «В корзину» не найдена"

    def test_add_to_bookmarks_button_visible(self, driver: WebDriver) -> None:
        """UI-05: Кнопка «В избранное» видна на карточке товара."""
        page = ProductPage(driver).open_product(
            "https://www.chitai-gorod.ru/product/tri-tovarishcha-2666861"
        )
        assert page.is_add_to_bookmarks_button_visible()
        "Кнопка «В избранное» не найдена"

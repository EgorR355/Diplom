from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver

from pages.base_page import BasePage


class ProductPage(BasePage):
    """Page Object страницы товара."""

    ADD_TO_CART_BUTTON = (
        By.CSS_SELECTOR,
        "button[data-testid-button-mini-product-card='canBuy']",
    )
    ADD_TO_BOOKMARKS_BUTTON = (
        By.CSS_SELECTOR,
        "button[data-testid-fav-button-mini-product-card='canBookmark']",
    )
    PRODUCT_TITLE = (By.CSS_SELECTOR, "h1")

    def __init__(self, driver: WebDriver) -> None:
        super().__init__(driver)

    def open_product(self, url: str) -> "ProductPage":
        """Открыть страницу товара по URL."""
        self.open(url)
        return self

    def get_title(self) -> str:
        """Получить заголовок товара."""
        return self.find_visible(self.PRODUCT_TITLE).text

    def is_add_to_cart_button_visible(self) -> bool:
        """Проверить, видна ли кнопка «Купить»."""
        return self.is_visible(self.ADD_TO_CART_BUTTON)

    def is_add_to_bookmarks_button_visible(self) -> bool:
        """Проверить, видна ли кнопка «В закладки»."""
        return self.is_visible(self.ADD_TO_BOOKMARKS_BUTTON)

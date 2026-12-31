from typing import List

from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement

from pages.base_page import BasePage


class SearchPage(BasePage):

    URL = "https://www.chitai-gorod.ru/search"

    SEARCH_INPUT = (By.CSS_SELECTOR, "input#app-search")
    SEARCH_BUTTON = (By.CSS_SELECTOR, "button[aria-label='Найти']")
    PRODUCT_CARDS = (By.CSS_SELECTOR, "article.product-card-base")
    EMPTY_MESSAGE = (By.CSS_SELECTOR, "h1.search-title__head")

    def __init__(self, driver: WebDriver) -> None:
        super().__init__(driver)

    def open_search(self) -> "SearchPage":
        """Открыть страницу поиска."""
        self.open(self.URL)
        return self

    def search(self, query: str) -> "SearchPage":
        """Выполнить поиск по запросу."""
        self.click(self.SEARCH_BUTTON)
        self.enter_text(self.SEARCH_INPUT, query)
        self.click(self.SEARCH_BUTTON)
        return self

    def get_product_cards(self) -> List[WebElement]:
        """Получить список карточек товаров."""
        return self.driver.find_elements(*self.PRODUCT_CARDS)

    def is_empty_message_visible(self) -> bool:
        """Проверить, отображается ли сообщение о пустом результате."""
        return self.is_visible(self.EMPTY_MESSAGE)

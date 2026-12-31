from typing import Tuple

from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class BasePage:
    """Базовый класс для всех Page Object."""

    def __init__(self, driver: WebDriver, timeout: int = 10) -> None:
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def open(self, url: str) -> "BasePage":
        """Открыть URL."""
        self.driver.get(url)
        return self

    def find_element(self, locator: Tuple[str, str]) -> WebElement:
        """Найти элемент с ожиданием присутствия в DOM."""
        return self.wait.until(EC.presence_of_element_located(locator))

    def find_clickable(self, locator: Tuple[str, str]) -> WebElement:
        """Найти элемент, который можно кликнуть."""
        return self.wait.until(EC.element_to_be_clickable(locator))

    def find_visible(self, locator: Tuple[str, str]) -> WebElement:
        """Найти видимый элемент."""
        return self.wait.until(EC.visibility_of_element_located(locator))

    def click(self, locator: Tuple[str, str]) -> None:
        """Кликнуть по элементу."""
        self.find_clickable(locator).click()

    def enter_text(self, locator: Tuple[str, str], text: str) -> None:
        """Ввести текст в поле."""
        element = self.find_visible(locator)
        element.click()
        element.clear()
        element.send_keys(text)

    def is_visible(self, locator: Tuple[str, str]) -> bool:
        """Проверить, видим ли элемент (без исключения при таймауте)."""
        try:
            self.find_visible(locator)
            return True
        except Exception:
            return False

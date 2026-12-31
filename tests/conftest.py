import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

from api_client.client import ChitaiGorodAPI
from config import HEADLESS


@pytest.fixture(scope="session")
def api_client() -> ChitaiGorodAPI:
    """Сессионный API-клиент."""
    return ChitaiGorodAPI()


@pytest.fixture(scope="function")
def driver() -> webdriver.Chrome:
    """Создаёт новый браузер для каждого теста."""
    options = Options()
    if HEADLESS:
        options.add_argument("--headless")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--window-size=1920,1080")

    service = Service(ChromeDriverManager().install())
    browser = webdriver.Chrome(service=service, options=options)
    browser.implicitly_wait(5)
    yield browser
    browser.quit()

import os
from dotenv import load_dotenv

load_dotenv()

BASE_URL: str = os.getenv("BASE_URL", "https://www.chitai-gorod.ru")
API_BASE_URL: str = os.getenv("API_BASE_URL", "https://web-agr.chitai-gorod.ru")
API_TOKEN: str = os.getenv("API_TOKEN", "")
CITY_ID: int = int(os.getenv("CITY_ID", "213"))
HEADLESS: bool = os.getenv("HEADLESS", "True").lower() == "true"

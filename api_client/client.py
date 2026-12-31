import requests

from config import API_BASE_URL, API_TOKEN, CITY_ID


class ChitaiGorodAPI:
    """Обёртка над API Читай-города."""

    def __init__(
            self, base_url: str = API_BASE_URL, token: str = API_TOKEN
            ) -> None:
        self.base_url = base_url
        self.session = requests.Session()
        self.session.headers.update({"Authorization": token})

    def search_products(
            self, phrase: str, page: int = 1, limit: int = 12
            ) -> requests.Response:
        """Поиск книг по фразе."""
        params = {"phrase": phrase, "page": page, "limit": limit}
        return self.session.get(
            f"{self.base_url}/web/api/v2/search/product", params=params
            )

    def add_to_cart(self, book_id: int) -> requests.Response:
        """Добавить книгу в корзину."""
        url = "https://web-gate.chitai-gorod.ru/api/v1/cart/product"
        body = {"id": book_id, "adData": {"item_list_name": "product-page"}}
        return self.session.post(url, json=body)

    def get_cart(self) -> requests.Response:
        """Получить содержимое корзины."""
        url = "https://web-gate.chitai-gorod.ru/api/v1/cart"
        return self.session.get(url)

    def add_to_bookmarks(self, book_id: int) -> requests.Response:
        """Добавить книгу в избранное."""
        url = "https://web-gate.chitai-gorod.ru/api/v1/bookmarks"
        return self.session.post(url, json={"Id": book_id})

    def get_bookmarks(self) -> requests.Response:
        """Получить список избранного."""
        params = {
            "customerCityId": CITY_ID,
            "bookmarksPage": "true",
            "page": 1,
            "perPage": 30,
            "include": "productHighRatingReviewFromOtherCustomers",
        }
        return self.session.get(
            f"{self.base_url}/web/api/v3/bookmarks", params=params
            )

    def delete_bookmark(self, book_id: int) -> requests.Response:
        """Удалить книгу из избранного."""
        url = f"https://web-gate.chitai-gorod.ru/api/v1/bookmarks/{book_id}"
        return self.session.delete(url)

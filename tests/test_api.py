import pytest
import requests

from api_client.client import ChitaiGorodAPI


@pytest.mark.api
class TestSearchAPI:
    """API-тесты поиска книг."""

    def test_search_by_phrase_returns_products(
            self, api_client: ChitaiGorodAPI
            ) -> None:
        """API1: Поиск по фразе возвращает товары."""
        response = api_client.search_products("Ремарк")
        assert response.status_code == 200
        data = response.json()
        products = [
            item for item in data["included"] if item["type"] == "product"
            ]
        assert len(products) > 0, "Поиск не вернул ни одного товара"

    def test_empty_search_returns_no_products(
            self, api_client: ChitaiGorodAPI
            ) -> None:
        """API7: Пустой поиск не возвращает товары."""
        response = api_client.search_products("")
        assert response.status_code in (200, 400)
        if response.status_code == 200:
            data = response.json()
            products = [
                item for item in data["included"] if item["type"] == "product"
                ]
            assert len(products) == 0, "Пустой поиск вернул товары"


@pytest.mark.api
class TestCartAPI:
    """API-тесты корзины."""

    def test_add_to_cart_and_verify(self, api_client: ChitaiGorodAPI) -> None:
        """API3: Добавление книги в корзину и проверка."""
        book_id = 2666861
        add_response = api_client.add_to_cart(book_id)
        if add_response.status_code == 403:
            pytest.skip("403 Forbidden — защита Cloudflare, тест пропущен")
        assert add_response.status_code in (200, 201)

        cart_response = api_client.get_cart()
        if cart_response.status_code == 403:
            pytest.skip("403 Forbidden — защита Cloudflare, тест пропущен")
        assert cart_response.status_code == 200
        cart_data = cart_response.json()
        assert any(p["goodsId"] == book_id for p in cart_data["products"])

    def test_add_nonexistent_product_returns_error(
        self, api_client: ChitaiGorodAPI
    ) -> None:
        """API4: Добавление несуществующего товара возвращает ошибку."""
        response = api_client.add_to_cart(999999999)
        if response.status_code == 403:
            pytest.skip("403 Forbidden — защита Cloudflare, тест пропущен")
        assert response.status_code in (400, 404)
        assert "не существует" in response.json()["message"].lower()


@pytest.mark.api
class TestBookmarksAPI:
    """API-тесты избранного."""

    def test_add_to_bookmarks(self, api_client: ChitaiGorodAPI) -> None:
        """API5: Добавление книги в избранное."""
        book_id = 2454296
        response = api_client.add_to_bookmarks(book_id)
        if response.status_code == 403:
            pytest.skip("403 Forbidden — защита Cloudflare, тест пропущен")
        assert response.status_code in (200, 201)

    def test_delete_bookmark_and_verify(
            self, api_client: ChitaiGorodAPI
            ) -> None:
        """API2: Удаление книги из избранного и проверка."""
        book_id = 2454296
        add_response = api_client.add_to_bookmarks(book_id)
        if add_response.status_code == 403:
            pytest.skip("403 Forbidden — защита Cloudflare, тест пропущен")

        delete_response = api_client.delete_bookmark(book_id)
        if delete_response.status_code == 403:
            pytest.skip("403 Forbidden — защита Cloudflare, тест пропущен")
        assert delete_response.status_code in (200, 204)

        bookmarks_response = api_client.get_bookmarks()
        if bookmarks_response.status_code == 403:
            pytest.skip("403 Forbidden — защита Cloudflare, тест пропущен")
        assert bookmarks_response.status_code == 200
        assert str(book_id) not in bookmarks_response.text

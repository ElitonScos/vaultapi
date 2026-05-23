import pytest

ITEM_PAYLOAD = {"title": "Notebook Dell", "description": "Usado para trabalho", "price": "2999.90"}


class TestCreateItem:
    def test_create_success(self, client, auth_headers):
        resp = client.post("/items/", json=ITEM_PAYLOAD, headers=auth_headers)
        assert resp.status_code == 201
        data = resp.json()
        assert data["title"] == ITEM_PAYLOAD["title"]
        assert float(data["price"]) == float(ITEM_PAYLOAD["price"])
        assert "owner" in data

    def test_create_without_auth(self, client):
        resp = client.post("/items/", json=ITEM_PAYLOAD)
        assert resp.status_code == 401

    def test_create_negative_price(self, client, auth_headers):
        resp = client.post("/items/", json={**ITEM_PAYLOAD, "price": "-1.00"}, headers=auth_headers)
        assert resp.status_code == 422


class TestListItems:
    def test_list_empty(self, client, auth_headers):
        resp = client.get("/items/", headers=auth_headers)
        assert resp.status_code == 200
        assert resp.json()["total"] == 0
        assert resp.json()["items"] == []

    def test_list_with_items(self, client, auth_headers):
        client.post("/items/", json=ITEM_PAYLOAD, headers=auth_headers)
        client.post("/items/", json={**ITEM_PAYLOAD, "title": "Mouse Logitech"}, headers=auth_headers)
        resp = client.get("/items/", headers=auth_headers)
        assert resp.json()["total"] == 2

    def test_search_by_title(self, client, auth_headers):
        client.post("/items/", json=ITEM_PAYLOAD, headers=auth_headers)
        client.post("/items/", json={**ITEM_PAYLOAD, "title": "Mouse Logitech"}, headers=auth_headers)
        resp = client.get("/items/?search=notebook", headers=auth_headers)
        assert resp.json()["total"] == 1
        assert resp.json()["items"][0]["title"] == "Notebook Dell"

    def test_pagination(self, client, auth_headers):
        for i in range(5):
            client.post("/items/", json={**ITEM_PAYLOAD, "title": f"Item {i}"}, headers=auth_headers)
        resp = client.get("/items/?skip=0&limit=3", headers=auth_headers)
        assert len(resp.json()["items"]) == 3


class TestUpdateItem:
    def test_update_success(self, client, auth_headers):
        item = client.post("/items/", json=ITEM_PAYLOAD, headers=auth_headers).json()
        resp = client.put(f"/items/{item['id']}", json={"title": "Atualizado"}, headers=auth_headers)
        assert resp.status_code == 200
        assert resp.json()["title"] == "Atualizado"

    def test_update_not_found(self, client, auth_headers):
        resp = client.put("/items/9999", json={"title": "Item inexistente"}, headers=auth_headers)
        assert resp.status_code == 404


class TestDeleteItem:
    def test_delete_success(self, client, auth_headers):
        item = client.post("/items/", json=ITEM_PAYLOAD, headers=auth_headers).json()
        resp = client.delete(f"/items/{item['id']}", headers=auth_headers)
        assert resp.status_code == 204
        resp = client.get(f"/items/{item['id']}", headers=auth_headers)
        assert resp.status_code == 404

    def test_delete_not_found(self, client, auth_headers):
        resp = client.delete("/items/9999", headers=auth_headers)
        assert resp.status_code == 404

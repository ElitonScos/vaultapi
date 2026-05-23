import pytest


class TestRegister:
    def test_register_success(self, client, user_payload):
        resp = client.post("/auth/register", json=user_payload)
        assert resp.status_code == 201
        data = resp.json()
        assert data["email"] == user_payload["email"]
        assert data["name"] == user_payload["name"]
        assert "hashed_password" not in data

    def test_register_duplicate_email(self, client, user_payload, registered_user):
        resp = client.post("/auth/register", json=user_payload)
        assert resp.status_code == 409
        assert "já cadastrado" in resp.json()["detail"]

    def test_register_invalid_email(self, client):
        resp = client.post("/auth/register", json={"name": "X", "email": "nao-e-email", "password": "12345678"})
        assert resp.status_code == 422

    def test_register_short_password(self, client):
        resp = client.post("/auth/register", json={"name": "X", "email": "x@x.com", "password": "123"})
        assert resp.status_code == 422


class TestLogin:
    def test_login_success(self, client, user_payload, registered_user):
        resp = client.post(
            "/auth/login",
            data={"username": user_payload["email"], "password": user_payload["password"]},
        )
        assert resp.status_code == 200
        assert "access_token" in resp.json()
        assert resp.json()["token_type"] == "bearer"

    def test_login_wrong_password(self, client, user_payload, registered_user):
        resp = client.post(
            "/auth/login",
            data={"username": user_payload["email"], "password": "errada"},
        )
        assert resp.status_code == 401

    def test_login_nonexistent_user(self, client):
        resp = client.post(
            "/auth/login",
            data={"username": "ninguem@teste.com", "password": "qualquer"},
        )
        assert resp.status_code == 401


class TestProtectedRoutes:
    def test_access_without_token(self, client):
        resp = client.get("/users/me")
        assert resp.status_code == 401

    def test_access_with_invalid_token(self, client):
        resp = client.get("/users/me", headers={"Authorization": "Bearer token-invalido"})
        assert resp.status_code == 401

    def test_access_with_valid_token(self, client, auth_headers):
        resp = client.get("/users/me", headers=auth_headers)
        assert resp.status_code == 200

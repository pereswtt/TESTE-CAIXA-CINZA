from fastapi.testclient import TestClient

from app.main import app, get_supabase_auth


class FakeSupabaseAuth:
    async def signup(self, email: str, password: str) -> dict:
        return {
            "access_token": "signup-token",
            "token_type": "bearer",
            "user": {"id": "user-1", "email": email},
        }

    async def login(self, email: str, password: str) -> dict:
        if email == "bloqueado@example.com":
            raise RuntimeError("Credenciais invalidas")
        return {
            "access_token": "login-token",
            "refresh_token": "refresh-token",
            "expires_in": 3600,
            "token_type": "bearer",
            "user": {"id": "user-1", "email": email},
        }

    async def recover(self, email: str) -> dict:
        return {}

    async def get_user(self, access_token: str) -> dict:
        if access_token != "login-token":
            raise Exception("Token invalido")
        return {"id": "user-1", "email": "teste@example.com"}


def fake_auth() -> FakeSupabaseAuth:
    return FakeSupabaseAuth()


app.dependency_overrides[get_supabase_auth] = fake_auth
client = TestClient(app)


def test_health() -> None:
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_register() -> None:
    response = client.post(
        "/auth/register",
        json={"email": "novo@example.com", "password": "Senha123!"},
    )
    assert response.status_code == 201
    assert response.json()["user"]["email"] == "novo@example.com"


def test_login() -> None:
    response = client.post(
        "/auth/login",
        json={"email": "teste@example.com", "password": "Senha123!"},
    )
    assert response.status_code == 200
    assert response.json()["access_token"] == "login-token"


def test_recover() -> None:
    response = client.post(
        "/auth/recover",
        json={"email": "teste@example.com"},
    )
    assert response.status_code == 200
    assert "recuperacao" in response.json()["message"]


def test_me_requires_bearer_token() -> None:
    response = client.get("/auth/me", headers={"Authorization": "Bearer login-token"})
    assert response.status_code == 200
    assert response.json()["email"] == "teste@example.com"

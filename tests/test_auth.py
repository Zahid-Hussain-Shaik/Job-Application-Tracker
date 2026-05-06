def test_signup_hashes_password_and_login_returns_jwt(client):
    signup = client.post(
        "/api/v1/auth/signup",
        json={"email": "alex@example.com", "full_name": "Alex Ray", "password": "StrongPass123"},
    )

    assert signup.status_code == 201
    assert signup.json()["email"] == "alex@example.com"
    assert "hashed_password" not in signup.json()

    login = client.post(
        "/api/v1/auth/login",
        json={"email": "alex@example.com", "password": "StrongPass123"},
    )

    assert login.status_code == 200
    assert login.json()["token_type"] == "bearer"
    assert login.json()["access_token"]


def test_protected_route_rejects_missing_token(client):
    response = client.get("/api/v1/applications")

    assert response.status_code == 403


def test_duplicate_signup_is_rejected(client):
    payload = {"email": "alex@example.com", "full_name": "Alex Ray", "password": "StrongPass123"}

    assert client.post("/api/v1/auth/signup", json=payload).status_code == 201
    response = client.post("/api/v1/auth/signup", json=payload)

    assert response.status_code == 409


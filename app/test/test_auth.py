def test_signup_login(client):
    response = client.post(
        "/api/v1/auth/signup",
        json={
            "username": "string",
            "email": "peter@gmail.com",
            "bio": "string",
            "role": "string",
            "avatar_url": "string",
            "password": "string",
        },
    )
    assert response.status_code == 201
    data = response.json()
    assert data["email"] == "peter@gmail.com"
    assert "id" in data

    response = client.post(
        "/api/v1/auth/login",
        data={
            "username": "peter@gmail.com",
            "password": "string",
        },
    )
    assert response.status_code == 200
    token_data = response.json()
    assert "access_token" in token_data
    assert token_data["token_type"] == "bearer"


def test_signup_existing_email(client):
    response = client.post(
        "/api/v1/auth/signup",
        json={
            "username": "string",
            "email": "peter@gmail.com",
            "bio": "string",
            "role": "string",
            "avatar_url": "string",
            "password": "string",
        },
    )
    assert response.status_code == 400


def test_login_invalide_credential(client):
    response = client.post(
        "/api/v1/auth/login",
        data={"username": "peter@gmail.com", "password": "wrongkey"},
    )

    assert response.status_code == 401


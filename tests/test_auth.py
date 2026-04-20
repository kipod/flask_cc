def register(client, username="newuser", email="new@example.com", password="password123"):
    return client.post(
        "/auth/register",
        data={
            "username": username,
            "email": email,
            "password": password,
            "password2": password,
        },
        follow_redirects=True,
    )


def login(client, email, password):
    return client.post(
        "/auth/login",
        data={
            "email": email,
            "password": password,
        },
        follow_redirects=True,
    )


class TestRegister:
    def test_register_success(self, client):
        response = register(client)
        assert response.status_code == 200
        assert "Registration successful" in response.text

    def test_register_duplicate_email(self, client, existing_user):
        response = register(client, email=existing_user["email"])
        assert "already registered" in response.text

    def test_register_duplicate_username(self, client, existing_user):
        response = register(client, username=existing_user["username"])
        assert "already taken" in response.text

    def test_register_password_mismatch(self, client):
        response = client.post(
            "/auth/register",
            data={
                "username": "newuser",
                "email": "new@example.com",
                "password": "password123",
                "password2": "different",
            },
            follow_redirects=True,
        )
        assert response.status_code == 200
        assert "Registration successful" not in response.text

    def test_register_short_password(self, client):
        response = register(client, password="short")
        assert "Registration successful" not in response.text


class TestLogin:
    def test_login_success(self, client, existing_user):
        response = login(client, existing_user["email"], existing_user["password"])
        assert response.status_code == 200
        assert existing_user["username"] in response.text

    def test_login_wrong_password(self, client, existing_user):
        response = login(client, existing_user["email"], "wrongpassword")
        assert "Invalid email or password" in response.text

    def test_login_unknown_email(self, client):
        response = login(client, "nobody@example.com", "password123")
        assert "Invalid email or password" in response.text


class TestLogout:
    def test_logout_redirects_to_login(self, client, existing_user):
        login(client, existing_user["email"], existing_user["password"])
        response = client.get("/auth/logout", follow_redirects=True)
        assert response.status_code == 200
        assert "Log In" in response.text

    def test_logout_requires_login(self, client):
        response = client.get("/auth/logout", follow_redirects=True)
        assert response.status_code == 200
        assert "Please log in" in response.text


class TestLanguageSwitching:
    def test_switch_to_ukrainian(self, client):
        client.get("/set-language/uk")
        response = client.get("/auth/login")
        assert "Вхід" in response.text

    def test_switch_to_spanish(self, client):
        client.get("/set-language/es")
        response = client.get("/auth/login")
        assert "Iniciar sesión" in response.text

    def test_switch_back_to_english(self, client):
        client.get("/set-language/uk")
        client.get("/set-language/en")
        response = client.get("/auth/login")
        assert "Login" in response.text

    def test_invalid_language_ignored(self, client):
        client.get("/set-language/uk")
        response = client.get("/set-language/xx", follow_redirects=True)
        assert response.status_code == 200
        # session lang stays as uk
        response = client.get("/auth/login")
        assert "Вхід" in response.text

def login(client, email, password):
    return client.post(
        "/auth/login", data={"email": email, "password": password}, follow_redirects=True
    )


class TestDashboard:
    def test_dashboard_requires_auth(self, client):
        response = client.get("/dashboard", follow_redirects=True)
        assert "Please log in" in response.text

    def test_dashboard_accessible_after_login(self, client, existing_user):
        login(client, existing_user["email"], existing_user["password"])
        response = client.get("/dashboard")
        assert response.status_code == 200
        assert existing_user["username"] in response.text

    def test_index_redirects_authenticated_to_dashboard(self, client, existing_user):
        login(client, existing_user["email"], existing_user["password"])
        response = client.get("/", follow_redirects=True)
        assert response.status_code == 200
        assert "Dashboard" in response.text

    def test_index_redirects_anonymous_to_login(self, client):
        response = client.get("/", follow_redirects=True)
        assert response.status_code == 200
        assert "Login" in response.text

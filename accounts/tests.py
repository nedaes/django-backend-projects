from django.contrib.auth import get_user_model
from rest_framework.test import APITestCase, APIClient
from rest_framework.authtoken.models import Token

User = get_user_model()
PASSWORD = "Local-Test-Example-Q8@"

class AccountTests(APITestCase):
    def test_register_hashes_password(self):
        response = self.client.post("/accounts/register/", {
            "username": "demo", "password": PASSWORD,
        }, format="json")
        self.assertEqual(response.status_code, 201)
        self.assertNotIn("password", response.data)
        self.assertTrue(User.objects.get(username="demo").check_password(PASSWORD))

    def test_weak_password_rejected(self):
        response = self.client.post("/accounts/register/", {
            "username": "demo", "password": "123",
        }, format="json")
        self.assertEqual(response.status_code, 400)
        self.assertFalse(User.objects.filter(username="demo").exists())

    def test_duplicate_username_rejected(self):
        User.objects.create_user("demo", password=PASSWORD)
        response = self.client.post("/accounts/register/", {
            "username": "demo", "password": PASSWORD,
        }, format="json")
        self.assertEqual(response.status_code, 400)

    def test_token_login_logout(self):
        user = User.objects.create_user("demo", password=PASSWORD)
        response = self.client.post("/accounts/login/", {
            "username": user.username, "password": PASSWORD,
        }, format="json")
        self.assertEqual(response.status_code, 200)
        client = APIClient()
        client.credentials(HTTP_AUTHORIZATION="Token " + response.data["token"])
        self.assertEqual(client.get("/blog/posts/").status_code, 200)
        self.assertEqual(client.post("/accounts/logout/").status_code, 204)
        self.assertFalse(Token.objects.filter(user=user).exists())
        self.assertEqual(client.get("/blog/posts/").status_code, 401)

    def test_invalid_login(self):
        User.objects.create_user("demo", password=PASSWORD)
        response = self.client.post("/accounts/login/", {
            "username": "demo", "password": "wrong",
        }, format="json")
        self.assertEqual(response.status_code, 400)
        self.assertEqual(Token.objects.count(), 0)

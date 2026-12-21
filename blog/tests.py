from django.contrib.auth import get_user_model
from rest_framework.authtoken.models import Token
from rest_framework.test import APITestCase
from .models import Post

User = get_user_model()

class BlogTests(APITestCase):
    @classmethod
    def setUpTestData(cls):
        cls.owner = User.objects.create_user("owner")
        cls.other = User.objects.create_user("other")
        cls.staff = User.objects.create_user("staff", is_staff=True)
        cls.post = Post.objects.create(author=cls.owner, text="A sample post")

    def authenticate(self, user):
        token, _ = Token.objects.get_or_create(user=user)
        self.client.credentials(HTTP_AUTHORIZATION="Token " + token.key)

    def test_unauthenticated_list_rejected(self):
        self.assertEqual(self.client.get("/blog/posts/").status_code, 401)

    def test_unauthenticated_detail_rejected(self):
        self.assertEqual(self.client.get(f"/blog/posts/{self.post.pk}/").status_code, 401)

    def test_read_authenticated(self):
        self.authenticate(self.other)
        response = self.client.get(f"/blog/posts/{self.post.pk}/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data["id"], self.post.pk)

    def test_create_assigns_authenticated_author(self):
        self.authenticate(self.other)
        response = self.client.post("/blog/posts/", {
            "text": "My post", "author": self.owner.pk,
        }, format="json")
        self.assertEqual(response.status_code, 201)
        self.assertEqual(Post.objects.get(pk=response.data["id"]).author, self.other)

    def test_empty_text_rejected(self):
        self.authenticate(self.owner)
        self.assertEqual(self.client.post("/blog/posts/", {"text": ""}, format="json").status_code, 400)

    def test_non_owner_cannot_delete(self):
        self.authenticate(self.other)
        self.assertEqual(self.client.delete(f"/blog/posts/{self.post.pk}/").status_code, 403)
        self.assertTrue(Post.objects.filter(pk=self.post.pk).exists())

    def test_owner_can_delete(self):
        self.authenticate(self.owner)
        self.assertEqual(self.client.delete(f"/blog/posts/{self.post.pk}/").status_code, 204)
        self.assertFalse(Post.objects.filter(pk=self.post.pk).exists())

    def test_staff_can_delete(self):
        self.authenticate(self.staff)
        self.assertEqual(self.client.delete(f"/blog/posts/{self.post.pk}/").status_code, 204)

    def test_missing_post_returns_404(self):
        self.authenticate(self.owner)
        self.assertEqual(self.client.get("/blog/posts/99999/").status_code, 404)

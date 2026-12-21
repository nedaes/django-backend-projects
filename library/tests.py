from rest_framework.test import APITestCase
from .models import Book

class BookSearchTests(APITestCase):
    @classmethod
    def setUpTestData(cls):
        Book.objects.create(name="Python Basics", author="Sample Author", price=300)
        Book.objects.create(name="Advanced Python", author="Other Author", price=600)
        Book.objects.create(name="SQL Basics", author="Sample Author", price=500)

    def test_public_list(self):
        response = self.client.get("/library/books/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data), 3)

    def test_combined_filters(self):
        response = self.client.get("/library/books/", {
            "name": "PYTHON", "author": "sample", "min_price": 300, "max_price": 300,
        })
        self.assertEqual(response.status_code, 200)
        self.assertEqual([b["name"] for b in response.data], ["Python Basics"])

    def test_invalid_range_rejected(self):
        response = self.client.get("/library/books/", {"min_price": 600, "max_price": 300})
        self.assertEqual(response.status_code, 400)

    def test_non_numeric_price_rejected(self):
        self.assertEqual(self.client.get("/library/books/?min_price=abc").status_code, 400)

    def test_no_matches(self):
        self.assertEqual(self.client.get("/library/books/?name=unmatched").data, [])

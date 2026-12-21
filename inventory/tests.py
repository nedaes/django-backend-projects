from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse
from .models import Address, Company, Category, Product

class InventoryAdminTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.admin = get_user_model().objects.create_superuser("inventory_admin")
        address = Address.objects.create(city="Example City", postal_address="Demo street")
        company = Company.objects.create(name="Sample Company", address=address)
        category = Category.objects.create(name="Sample Category")
        cls.first = Product.objects.create(name="First", price=100, company=company, category=category)
        cls.second = Product.objects.create(name="Second", price=200, company=company, category=category)

    def test_admin_requires_login(self):
        response = self.client.get(reverse("admin:inventory_product_changelist"))
        self.assertEqual(response.status_code, 302)
        self.assertIn("/admin/login/", response.url)

    def test_admin_list(self):
        self.client.force_login(self.admin)
        response = self.client.get(reverse("admin:inventory_product_changelist"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "First")
        self.assertContains(response, "Second")

    def test_bulk_deactivation_only_affects_selected_products(self):
        self.client.force_login(self.admin)
        response = self.client.post(reverse("admin:inventory_product_changelist"), {
            "action": "make_inactive",
            "_selected_action": [str(self.first.pk)],
            "index": "0",
        })
        self.assertEqual(response.status_code, 302)
        self.first.refresh_from_db()
        self.second.refresh_from_db()
        self.assertFalse(self.first.is_active)
        self.assertTrue(self.second.is_active)

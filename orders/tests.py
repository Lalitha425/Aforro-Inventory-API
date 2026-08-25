from django.test import TestCase
from rest_framework.test import APIClient

from products.models import Category, Product
from stores.models import Store, Inventory


class OrderAPITest(TestCase):

    def setUp(self):
        self.client = APIClient()

        self.category = Category.objects.create(
            name="Electronics"
        )

        self.product = Product.objects.create(
            title="Laptop",
            description="Test laptop",
            price=50000,
            category=self.category
        )

        self.store = Store.objects.create(
            name="Test Store",
            location="Vizag"
        )

        self.inventory = Inventory.objects.create(
            store=self.store,
            product=self.product,
            quantity=5
        )

    def test_confirm_order(self):
        response = self.client.post(
            "/orders/",
            {
                "store_id": self.store.id,
                "items": [
                    {
                        "product_id": self.product.id,
                        "quantity_requested": 2
                    }
                ]
            },
            format="json"
        )

        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.data["status"], "CONFIRMED")

        self.inventory.refresh_from_db()
        self.assertEqual(self.inventory.quantity, 3)

    def test_reject_order_when_stock_insufficient(self):
        response = self.client.post(
            "/orders/",
            {
                "store_id": self.store.id,
                "items": [
                    {
                        "product_id": self.product.id,
                        "quantity_requested": 10
                    }
                ]
            },
            format="json"
        )

        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.data["status"], "REJECTED")

        self.inventory.refresh_from_db()
        self.assertEqual(self.inventory.quantity, 5)

    def test_product_autocomplete(self):
        response = self.client.get(
            "/products/autocomplete/",
            {"q": "Lap"}
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]["title"], "Laptop")
from decimal import Decimal

from django.core.management.base import BaseCommand

from products.models import Category, Product
from stores.models import Store, Inventory


class Command(BaseCommand):
    help = "Generate dummy data for the project"

    def handle(self, *args, **kwargs):

        # 1. Create 10+ categories
        categories = []

        for i in range(1, 11):
            category, _ = Category.objects.get_or_create(
                name=f"Category {i}"
            )
            categories.append(category)

        self.stdout.write("Categories ready.")

        # 2. Create 1000+ products
        existing_product_count = Product.objects.count()

        products_to_create = []

        for i in range(1, 1001):
            title = f"Product {i}"

            if not Product.objects.filter(title=title).exists():
                category = categories[(i - 1) % len(categories)]

                products_to_create.append(
                    Product(
                        title=title,
                        description=f"Description for Product {i}",
                        price=Decimal(100 + i),
                        category=category,
                    )
                )

        if products_to_create:
            Product.objects.bulk_create(
                products_to_create,
                batch_size=500
            )

        self.stdout.write(
            self.style.SUCCESS(
                f"Products ready. Total: {Product.objects.count()}"
            )
        )

        # 3. Create 20+ stores
        stores_to_create = []

        for i in range(1, 21):
            store_name = f"Store {i}"

            if not Store.objects.filter(name=store_name).exists():
                stores_to_create.append(
                    Store(
                        name=store_name,
                        location=f"Location {i}",
                    )
                )

        if stores_to_create:
            Store.objects.bulk_create(
                stores_to_create,
                batch_size=100
            )

        stores = list(Store.objects.all())
        products = list(Product.objects.all()[:300])

        self.stdout.write(
            self.style.SUCCESS(
                f"Stores ready. Total: {len(stores)}"
            )
        )

        # 4. Create inventory for at least 300 products per store
        inventory_to_create = []

        for store in stores:
            for product in products:
                inventory_to_create.append(
                    Inventory(
                        store=store,
                        product=product,
                        quantity=100,
                    )
                )

        if inventory_to_create:
            Inventory.objects.bulk_create(
                inventory_to_create,
                batch_size=1000,
                ignore_conflicts=True,
            )

        self.stdout.write(
            self.style.SUCCESS(
                f"Inventory ready. Total: {Inventory.objects.count()}"
            )
        )

        self.stdout.write(
            self.style.SUCCESS(
                "Dummy data generation completed successfully."
            )
        )
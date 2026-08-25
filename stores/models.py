from django.db import models

class Store(models.Model):
    name=models.CharField(max_length=100)
    location=models.CharField(max_length=50)

class Inventory(models.Model):
    store=models.ForeignKey("stores.Store",on_delete=models.CASCADE)
    product=models.ForeignKey("products.Product",on_delete=models.CASCADE)
    quantity=models.IntegerField()

    class Meta:
        constraints=[
            models.UniqueConstraint(
                fields=["store","product"],
                name="unique_store_product"
            )
        ]

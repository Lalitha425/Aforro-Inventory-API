from django.db import models
from django.core.cache import cache

class Category(models.Model):
    name=models.CharField(max_length=50,blank=False)

class Product(models.Model):
    title=models.CharField(max_length=15)
    description=models.TextField(blank=True)
    price=models.DecimalField(max_digits=10,decimal_places=2)
    category=models.ForeignKey("products.Category", on_delete=models.CASCADE)

    def save(self, *args, **kwargs):
        cache.clear()
        super().save(*args, **kwargs)

    def delete(self, *args, **kwargs):
        cache.clear()
        super().delete(*args, **kwargs)

from rest_framework import serializers
from .models import Inventory


class InventorySerializer(serializers.ModelSerializer):
    product_id = serializers.IntegerField(source="product.id", read_only=True)
    product_name = serializers.CharField(source="product.title", read_only=True)

    class Meta:
        model = Inventory
        fields = ["product_id", "product_name", "quantity"]
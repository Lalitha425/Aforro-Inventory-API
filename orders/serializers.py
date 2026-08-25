from rest_framework import serializers
from .models import Order,OrderItem
from stores.models import Store
from products.models import Product

class OrderItemSerializer(serializers.ModelSerializer):
    product_id=serializers.PrimaryKeyRelatedField(source="product",queryset=Product.objects.all())
    class Meta:
        model = OrderItem
        fields = ["product_id","quantity_requested"]

    def validate_quantity_requested(self, value):
        if  value > 0:
            return value
            
        raise serializers.ValidationError("quantity should not be less than 0 ")

class OrderSerializer(serializers.ModelSerializer):
    store_id = serializers.PrimaryKeyRelatedField(source="store",queryset=Store.objects.all())
    items=OrderItemSerializer(many=True)
    class Meta:
        model = Order
        fields = ["store_id","status","items","created_at"]
        read_only_fields = ["status","created_at"]
        
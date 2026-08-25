from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Order,OrderItem
from products.models import Product
from stores.models import Store,Inventory
from .serializers import OrderSerializer
from django.db import transaction

class OrderCreateView(APIView):
    def post(self, request):
        serializer=OrderSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        with transaction.atomic():
            validated_data = serializer.validated_data
            store = validated_data["store"]
            items = validated_data["items"]


            has_insufficient_stock = False
            for item in items:
                product = item["product"]
                quantity_requested = item["quantity_requested"]
                inventory = Inventory.objects.filter(
                            store=store,
                            product=product
                        ).first()
                if  inventory is None or quantity_requested > inventory.quantity:
                    has_insufficient_stock = True

            if has_insufficient_stock:
                order = Order.objects.create(store=store,status="REJECTED")

                for item in items:
                    product = item["product"]
                    quantity_requested = item["quantity_requested"]
                    OrderItem.objects.create(order=order,product=product,quantity_requested=quantity_requested)

                return Response(
                    OrderSerializer(order).data,
                    status=201
                )
            
            order = Order.objects.create(store=store,status="CONFIRMED")

            for item in items:
                product = item["product"]
                quantity_requested = item["quantity_requested"]
                inventory = Inventory.objects.filter(
                                    store=store,
                                    product=product).first()
                inventory.quantity -= quantity_requested
                inventory.save()
                OrderItem.objects.create(order=order,product=product,quantity_requested=quantity_requested)

            return Response(OrderSerializer(order).data,status=201)





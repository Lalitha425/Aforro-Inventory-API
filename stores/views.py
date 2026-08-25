from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Inventory
from .serializers import InventorySerializer
from orders.models import Order
from orders.serializers import OrderSerializer

class InventoryView(APIView):
    def get(self, request, store_id):
        inventory = Inventory.objects.filter(store_id=store_id)
        serializer = InventorySerializer(inventory, many=True)
        return Response(serializer.data)

class StoreOrdersView(APIView):
    def get(self, request, store_id):
        orders = Order.objects.filter(store_id=store_id).prefetch_related("items")
        serializer = OrderSerializer(orders, many=True)
        return Response(serializer.data)
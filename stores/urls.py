from django.urls import path
from .views import InventoryView, StoreOrdersView

urlpatterns = [
    path("inventory/<int:store_id>/", InventoryView.as_view()),
    path("stores/<int:store_id>/orders/", StoreOrdersView.as_view()),
]
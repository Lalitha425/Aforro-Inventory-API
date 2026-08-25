from django.db import models

class Order(models.Model):
    store=models.ForeignKey("stores.Store",on_delete=models.CASCADE)
    status=models.CharField(max_length=10,
                            choices= [("PENDING", "Pending"),
                                    ("CONFIRMED", "Confirmed"),
                                    ("REJECTED", "Rejected")])
    created_at=models.DateTimeField(auto_now_add=True)
    
class OrderItem(models.Model):
    order=models.ForeignKey("orders.Order",on_delete=models.CASCADE,related_name="items")
    product=models.ForeignKey("products.Product",on_delete=models.CASCADE)
    quantity_requested=models.IntegerField()
from celery import shared_task

from stores.models import Inventory


@shared_task
def generate_inventory_summary(store_id):
    inventory = Inventory.objects.filter(store_id=store_id)

    total_products = inventory.count()
    total_quantity = sum(item.quantity for item in inventory)

    return {
        "store_id": store_id,
        "total_products": total_products,
        "total_quantity": total_quantity,
    }
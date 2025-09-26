from django.db import models
from customer.models import CustomerModel
from products.models import ProductModel

class OrderModel(models.Model):
    customer = models.ForeignKey(CustomerModel, on_delete=models.CASCADE)
    product = models.ForeignKey(ProductModel, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField()
    order_date = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, choices=[('Pending', 'Pending'), ('Delivered', 'Delivered')], default='Pending')

    def __str__(self):
        return f"Order #{self.id} - {self.customer.full_name} - {self.product.product_name}"

from django.db import models
from product.models import Product

class Order(models.Model):
    user_name = models.CharField(max_length=100)
    email = models.EmailField()
    address = models.CharField(max_length=255)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    product_quantity = models.PositiveIntegerField()

    def __str__(self):
        return f"{self.user_name} - {self.product.name}"

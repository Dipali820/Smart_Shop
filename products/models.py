from django.db import models



# Create your models here.
class ProductModel(models.Model):
    product_name=models.CharField(max_length=30)
    price=models.FloatField()
    category=models.CharField(max_length=30)
    stock_quantity=models.IntegerField()
    is_available=models.BooleanField()
    
    def __str__(self):
        return self.product_name
    
    class Meta:
        db_table = 'products'
        managed = True
        verbose_name = 'ProductModel'
        verbose_name_plural = 'ModelNames'
        

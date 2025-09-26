from django.db import models

# Create your models here.

class CustomerModel(models.Model):
    full_name = models.CharField(max_length=50)            # Customer name
    phone_number = models.CharField(max_length=15)         # For contact and unique ID
    email = models.EmailField(unique=True)                 # Optional login or contact
    address = models.TextField()                           # Delivery or billing address
     
    is_active = models.BooleanField(default=True)          # Track if customer is active
    
    
    def __str__(self):
        return self.full_name
    
    class Meta:
        db_table = 'CustomerModel'
        managed = True
        verbose_name = 'CustomerModel'
        verbose_name_plural = 'ModelNames'

    


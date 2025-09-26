from django.db import models

class EmployeeModel(models.Model):
    ROLE_CHOICES = [
        ('Manager', 'Manager'),
        ('Cashier', 'Cashier'),
        ('Stocker', 'Stocker'),
        ('Cleaner', 'Cleaner'),
        ('Security', 'Security'),
        ('Other', 'Other'),
    ]

    employee_name = models.CharField(max_length=100)               # Full name of employee
    role = models.CharField(max_length=20, choices=ROLE_CHOICES)   # Designation
    phone_number = models.CharField(max_length=15, unique=True)    # Contact
    email = models.EmailField(unique=True, blank=True, null=True)  # Optional email
    address = models.TextField(blank=True)                         # Optional address
    join_date = models.DateField(auto_now_add=True)                # Date of joining
    is_active = models.BooleanField(default=True)                  # Currently working or not

    def __str__(self):
        return f"{self.employee_name} ({self.role})"

    class Meta:
        db_table = 'employee'
        verbose_name = 'Employee'
        verbose_name_plural = 'Employees'

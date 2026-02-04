from django.db import models
from django.contrib.auth.models import User


# Expense Model

class Expense(models.Model):
    CATEGORY_CHOICES = [
        ('Groceries', 'Groceries'),
        ('Utilities', 'Utilities'),
        ('Entertainment', 'Entertainment'),
        ('Transport', 'Transport'),
        ('Other', 'Other'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    description = models.TextField(blank=True)
    date = models.DateField()




    # using this we can see the proper data rather than the object
    def __str__(self):
        return f"{self.category} - {self.amount}"



# Income Model 

class Income(models.Model):
    FREQUENCY_CHOICES = [
        ('Monthly', 'Monthly'),
        ('Weekly', 'Weekly'),
        ('One-Time', 'One-Time'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    source = models.CharField(max_length=100)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    frequency = models.CharField(max_length=20, choices=FREQUENCY_CHOICES)
    is_recurring = models.BooleanField(default=False)
    date = models.DateField()

    def __str__(self):
        return f"{self.source} - {self.amount}"
    


# Budget model

from django.db import models
from django.contrib.auth.models import User

class BudgetEntry(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    category = models.CharField(max_length=50)
    budget_amount = models.DecimalField(max_digits=10, decimal_places=2)
    month = models.DateField()  # store first day of month

    def __str__(self):
        return f"{self.category} - {self.month}"


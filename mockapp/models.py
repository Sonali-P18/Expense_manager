from django.db import models
from django.utils import timezone
class User(models.Model):  
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    principal_amount = models.PositiveIntegerField()

    def __str__(self):
        return self.name

class Expense(models.Model): 
    CATEGORY_CHOICES = [
        ("food", "Food"),
        ("travel", "Travel"),
        ("shopping", "Shopping"),
        ("health", "Health"),
        ("miscellaneous", "Miscellaneous"),
    ]
    name = models.ForeignKey(User, on_delete=models.CASCADE)
    expname=models.CharField(max_length=100)
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)
    price = models.PositiveIntegerField()
    date = models.DateTimeField(default=timezone.now) 
from django import forms
from mockapp.models import User, Expense
from django.core.validators import MinValueValidator, MaxValueValidator

class UserForm(forms.ModelForm):
    principal_amount = forms.IntegerField(
        validators=[
            MinValueValidator(2000, message="Amount must be at least ₹2,000"),
            MaxValueValidator(100000, message="Amount cannot exceed ₹100,000")
        ]
    )
    
    class Meta:
        model = User
        fields = "__all__"

class ExpenseForm(forms.ModelForm):
    class Meta:
        model = Expense
        fields = "__all__"
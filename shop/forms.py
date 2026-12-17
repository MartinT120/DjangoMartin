from django import forms
from .models import Product


class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ["name", "category", "price", "description"]
        widgets = {
            "name": forms.TextInput(
                attrs={"placeholder": "Напр. ASUS ROG Strix GeForce RTX 4070 Ti Super 16GB"}
            ),
            "price": forms.NumberInput(
                attrs={"step": "0.01", "min": "0.01", "placeholder": "Напр. 899.00"}
            ),
            "description": forms.Textarea(
                attrs={
                    "rows": 4,
                    "placeholder": "Марка, архитектура, памет/честота, съвместимост...",
                }
            ),
        }

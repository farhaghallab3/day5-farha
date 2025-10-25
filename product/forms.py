from django import forms
from .models import Product

class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ['name', 'price', 'image', 'quantity']
        help_texts = {
            'name': 'Enter product name.',
            'quantity': 'Available quantity in stock.',
        }

    def clean_quantity(self):
        qty = self.cleaned_data['quantity']
        if qty < 0:
            raise forms.ValidationError("Quantity cannot be negative.")
        return qty

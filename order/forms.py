from django import forms
from .models import Order
from product.models import Product

class OrderForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = ['user_name', 'email', 'address', 'product', 'product_quantity']
        help_texts = {
            'product_quantity': 'Enter the number of items you want to buy.',
        }

    def clean(self):
        cleaned_data = super().clean()
        product = cleaned_data.get('product')
        qty = cleaned_data.get('product_quantity')

        if product and qty:
            if qty > product.quantity:
                raise forms.ValidationError(
                    f"Only {product.quantity} items left in stock."
                )
        return cleaned_data

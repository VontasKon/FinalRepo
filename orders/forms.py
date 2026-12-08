from django import forms
from .models import Order
class CheckoutForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = [
            'full_name',
            'email',
            'address_line',
            'city',
            'postal_code',
            'country',
        ]
        labels = {
            'full_name': 'Full Name',
            'email': 'Email Address',
            'address_line': 'Delivery Address',
            'city': 'City',
            'postal_code': 'Postal Code',
            'country': 'Country',
        }
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for field in self.fields.values():
            field.widget.attrs['class'] = (
                'form-control shadow-sm'
            )

from decimal import Decimal
from django import forms


class ProductSearchForm(forms.Form):

    q = forms.CharField(
        label='Search products',
        max_length=100,
        required=False,
        widget=forms.TextInput(
            attrs={
                'class': 'form-control shadow-sm',
                'placeholder': 'Search by name, description or category',
            }
        )
    )

    min_price = forms.DecimalField(
        label='Minimum price (€)',
        required=False,
        min_value=Decimal('0.00'),
        max_digits=10,
        decimal_places=2,
        widget=forms.NumberInput(
            attrs={
                'class': 'form-control shadow-sm',
                'placeholder': '0.00',
                'step': '0.01',
            }
        )
    )

    max_price = forms.DecimalField(
        label='Maximum price (€)',
        required=False,
        min_value=Decimal('0.00'),
        max_digits=10,
        decimal_places=2,
        widget=forms.NumberInput(
            attrs={
                'class': 'form-control shadow-sm',
                'placeholder': '50.00',
                'step': '0.01',
            }
        )
    )

    def clean(self):

        cleaned_data = super().clean()                                           
        min_price = cleaned_data.get('min_price')
        max_price = cleaned_data.get('max_price')

        if min_price is not None and max_price is not None:
            if min_price > max_price:
                self.add_error(
                    'max_price',
                    'Maximum price must be greater than or equal to minimum price.'
                )




        return cleaned_data

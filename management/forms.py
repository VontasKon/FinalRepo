from django import forms
from catalog.models import Product

class ProductForm(forms.ModelForm):
    price = forms.DecimalField(
        min_value=0,
        max_digits=10,
        decimal_places=2
    )
    class Meta:
        model = Product
        fields = [
            'name',
            'sku',
            'category',
            'description',
            'price',
            'stock',
            'image',
            'is_active',
        ]
        widgets = {
            'description': forms.Textarea(
                attrs={'rows': 4}
            ),
        }
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            if isinstance(field.widget, forms.CheckboxInput):
                field.widget.attrs['class'] = 'form-check-input'
            elif isinstance(field.widget, forms.Select):
                field.widget.attrs['class'] = 'form-select shadow-sm'
            else:
                field.widget.attrs['class'] = 'form-control shadow-sm'
from django import forms
from catalog.models import Product
from django.utils.text import slugify
from about.models import Employee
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



    def clean_name(self):
        name = self.cleaned_data['name']
        slug = slugify(name)

        if not slug:
            raise forms.ValidationError(
                'Please enter a valid product name.'
            )

        existing_products = Product.objects.filter(
            slug=slug
        )

        if self.instance.pk:
            existing_products = existing_products.exclude(
                pk=self.instance.pk
            )

        if existing_products.exists():
            raise forms.ValidationError(
                'A product with this name or URL already exists.'
            )

        return name

class EmployeeForm(forms.ModelForm):
    class Meta:
        model = Employee
        fields = [
            'name',
            'position',
            'description',
            'image',
        ]
        widgets = {
            'description': forms.Textarea(
                attrs={'rows': 4}
            ),
        }
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for field in self.fields.values():
            field.widget.attrs['class'] = (
                'form-control shadow-sm'
            )
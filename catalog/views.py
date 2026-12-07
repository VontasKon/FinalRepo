from django.shortcuts import render, get_object_or_404
from django.db.models import Q
from .models import Category, Product
from analytics.services import record_product_view #hi
from .recommendations import get_top_products
from .forms import ProductSearchForm #
from orders.models import CartItem

def index(request):
    categories = Category.objects.filter(
        parent__isnull=True
    ).order_by('name')
    top_products = get_top_products(request.user)
    context = {
        'categories': categories,
        'top_products': top_products,
    }
    return render(request, 'catalog/index.html', context)

def shop(request, category_slug=None):
    categories = Category.objects.filter(
        parent__isnull=True
    ).prefetch_related('subcategories').order_by('name')
    products = Product.objects.filter(
        is_active=True
    ).select_related('category').order_by('name')

    selected_category = None

    if category_slug:
        selected_category = get_object_or_404(
            Category,
            slug=category_slug
        )
        products = products.filter(
            Q(category=selected_category) | Q(category__parent=selected_category)
        )
    form = ProductSearchForm(request.GET) #so a form is created that holds the search attributes. i chose GET instead of POST as we are not modifying the database
    if form.is_valid(): #with validtaion on server side, if the constraints of forms.py have been established

        query = form.cleaned_data['q']
        min_price = form.cleaned_data['min_price'] #this follows your example, professor
        max_price = form.cleaned_data['max_price']
        if query: #seacrh by the name, descriptionn, or the category
            products = products.filter(
                Q(name__icontains=query) | #icontains does case insensitive search so we dont have to worry. In the midterm i had to turn everything in the text box into lowercase but this apporach is better
                Q(description__icontains=query) | #combine diffrent conditions using OR (Q allows this) 
                Q(category__name__icontains=query) |
                Q(category__parent__name__icontains=query)
            )

 #minimum price filtering
        if min_price is not None:
            products = products.filter(
                price__gte=min_price #G.T.E : Greater Than or Equal
            )
    #same for maxiumum
        if max_price is not None:
            products= products.filter(
                price__lte=max_price # L.T.E = Less Than or Equal
            )
    context = {
        'categories': categories,
        'products': products,
        'selected_category': selected_category,
        'form' :form,
    }
    return render(request, 'catalog/shop.html', context)



def product_detail(request, product_slug):
    product = get_object_or_404(
        Product.objects.select_related(
            'category',
            'category__parent'
        ),
        slug=product_slug,
        is_active=True
    )
    # Record successful product page visits
    if request.method == 'GET':
        record_product_view(request, product)

    cart_quantity = 0
    if request.user.is_authenticated:
        cart_item = CartItem.objects.filter(
            cart__user=request.user,
            product=product
        ).first()
        if cart_item:
            cart_quantity = cart_item.quantity


    context = {
        'product': product,
        'cart_quantity': cart_quantity,}
    return render(
        request,
        'catalog/product_detail.html',
        context
    )

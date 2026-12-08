from django.shortcuts import render, redirect

# Create your views here. oh i will
from django.contrib.auth.decorators import login_required
from .forms import RegistrationForm, ProfileForm
from .models import User


def register(request):
    if request.user.is_authenticated:
        return redirect('accounts:dashboard')
    if request.method == 'POST':
        form = RegistrationForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.role = User.Role.CUSTOMER
            user.is_staff = False
            user.is_superuser = False
            user.save()
            return redirect('accounts:login')
    else:
        form = RegistrationForm()
    return render(
        request,
        'accounts/register.html',
        {'form': form})

@login_required
def profile(request):
    if request.method == 'POST':
        form = ProfileForm(
            request.POST,
            instance=request.user
        )
        if form.is_valid():
            form.save()
            return redirect('accounts:dashboard')
    else:

        form = ProfileForm(instance=request.user)
    return render(
        request,
        'accounts/profile.html',
        {'form': form})


@login_required
def dashboard(request):
    recent_views = request.user.product_views.select_related(
        'product'
    ).filter(
        product__is_active=True
    ).order_by('-viewed_at')[:5]

    orders=request.user.orders.prefetch_related(
        'items'
    ).order_by('-created_at')

    context = {
        'recent_views': recent_views,
        'orders' : orders,
    }
    return render(
        request,
        'accounts/dashboard.html',
        context
    )

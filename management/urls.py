from django.urls import path
from . import views
app_name = 'management'
urlpatterns = [
    path('', views.add_product, name='index'),
]
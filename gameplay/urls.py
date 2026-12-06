from django.urls import path
from . import views
app_name = 'gameplay'
urlpatterns = [
    path('', views.dice_roller, name='dice_roller'),
]
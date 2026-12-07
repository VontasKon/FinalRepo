"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static 


#INTERNAL SERVER ERROR TEST - LEFT HERE ON PURPOSE TO SHOWCASE SOME TESTING PROCESS TO PROFESSOR
#def test_error(request):
#    raise Exception("Testing custom 500 page")
#    path('test-error/', test_error), 


urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('catalog.urls')),
    path('contact/', include('contact.urls')),
    path('about/', include('about.urls')),
    path('accounts/', include('accounts.urls')),
    path('analytics/', include('analytics.urls')),
    path('dice-roller/', include('gameplay.urls')),
    path('orders/', include('orders.urls')),
    path('management/', include('management.urls')),
]


if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT
    )
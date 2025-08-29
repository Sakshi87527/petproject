"""
URL configuration for petproject project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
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
from django.urls import path
from petapp.views import PetListView,PetListViewCM,DetailView
from django.conf import settings
from django.conf.urls.static import static
from petapp import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('petlist/',PetListView.as_view(),name="petlist"),
    path('petlistage/',PetListViewCM.as_view(),name="petlistage"),
    path('detailpet/<int:pk>/',DetailView.as_view(),name="detailpet"),
    path('search/',views.search,name='search'),
    path('registration/',views.registraion,name="registration")
    ]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)



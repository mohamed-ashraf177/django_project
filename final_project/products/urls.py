from django.urls import path
from . import views

urlpatterns = [
    path('', views.products, name='products'),
    path('<str:category>/<int:id>/', views.product, name='product'),
]

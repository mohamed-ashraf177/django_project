from django.urls import path
from . import views

urlpatterns = [
    path('', views.products, name='products'),
    path('category/<str:category_name>/', views.category, name='category'),
    path('<str:category>/<int:id>/', views.product, name='product'),
]

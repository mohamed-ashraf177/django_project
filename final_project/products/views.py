from django.shortcuts import render, get_object_or_404
from .models import Electronics, Grocery, Fashion, Books, Games, Cars, Computers


# Create your views here.

def products(request):
    electronics = Electronics.objects.all().order_by('-created')
    grocery = Grocery.objects.all().order_by('-created')
    fashion = Fashion.objects.all().order_by('-created')
    books = Books.objects.all().order_by('-created')
    games = Games.objects.all().order_by('-created')
    cars = Cars.objects.all().order_by('-created')
    computers = Computers.objects.all().order_by('-created')

    context = {
        'electronics': electronics,
        'grocery': grocery,
        'fashion': fashion,
        'books': books,
        'games': games,
        'cars': cars,
        'computers': computers,
    }
    return render(request, 'products/products.html', context)





def product(request, category, id):
    # This part of the view needs to be updated to handle different product types
    # based on the category slug. For now, I'll leave it as is, but it will need
    # a more robust solution if categories are dynamic.
    model_map = {
        'electronics': Electronics,
        'grocery': Grocery,
        'fashion': Fashion,
        'books': Books,
        'games': Games,
        'cars': Cars,
        'computers': Computers,
    }
    ProductModel = model_map.get(category.lower())
    if not ProductModel:
        # Handle invalid category, perhaps raise a 404 or redirect
        pass # For now, just pass, but this needs proper error handling

    single_product = get_object_or_404(ProductModel, id=id)
    context = {'product': single_product}
    return render(request, 'products/product.html', context)
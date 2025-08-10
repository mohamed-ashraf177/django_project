from django.shortcuts import render, get_object_or_404
from .models import Electronics, Grocery, Fashion, Books, Games, Cars, Computers


# Create your views here.

def products(request):
    model_map = {
        'electronics': Electronics,
        'grocery': Grocery,
        'fashion': Fashion,
        'books': Books,
        'games': Games,
        'cars': Cars,
        'computers': Computers,
    }
    context = {
        name: model.objects.all().order_by('-created')
        for name, model in model_map.items()
    }
    return render(request, 'products/products.html', context)





def product(request, category, id):
    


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
    
    single_product = get_object_or_404(ProductModel, id=id)
    context = {'product': single_product}
    return render(request, 'products/product.html', context)
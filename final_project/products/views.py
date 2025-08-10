from django.shortcuts import render, get_object_or_404
from .models import Electronics, Grocery, Fashion, Books, Games, Cars, Computers


# Create your views here.

def products(request):
    product_model = {
        'electronics': Electronics,
        'grocery': Grocery,
        'fashion': Fashion,
        'books': Books,
        'games': Games,
        'cars': Cars,
        'computers': Computers
    }

    context = {}
    name_query = request.GET.get('name')

    for category, model in product_model.items():
        queryset = model.objects.all().order_by('-created')
        if name_query:
            queryset = queryset.filter(name__icontains=name_query)
        context[category] = queryset

    return render(request, 'products/products.html', context)






def product(request, category, id):
    
    
    # This view can be used to display a single product's details
    # You can pass the product ID or slug to fetch the specific product
    
    product_model = {
        'electronics': Electronics,
        'grocery': Grocery,
        'fashion': Fashion,
        'books': Books,
        'games': Games,
        'cars': Cars,
        'computers': Computers,
    }

    model = product_model.get(category.lower())
    product_instance = get_object_or_404(model, id=id)
    context = {'product': product_instance}
    # Render the product detail template with the product context
    return render(request, 'products/product.html', context)
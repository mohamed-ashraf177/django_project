from django.shortcuts import render, get_object_or_404
from .models import Electronics, Grocery, Fashion, Books, Games, Cars, Computers


# Create your views here.

def products(request):
    product_models = {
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

    for category, model in product_models.items():
        queryset = model.objects.all().order_by('-created')
        if name_query:
            queryset = queryset.filter(name__icontains=name_query)
        context[category] = queryset

    return render(request, 'products/products.html', context)






def product(request, category, id):
    
    
    # This view can be used to display a single product's details
    # You can pass the product ID or slug to fetch the specific product
    

    model_map = {
        'electronics': Electronics,
        'grocery': Grocery,
        'fashion': Fashion,
        'books': Books,
        'games': Games,
        'cars': Cars,
        'computers': Computers,
    }

    model = model_map.get(category.lower())
    product = get_object_or_404(model, id=id)
    context = {        
        'name': product.name,
        'price': getattr(product, 'price', ''),
        'description': getattr(product, 'description', ''),
        'image': product.image.url if product.image else None,
        'quantity': getattr(product, 'quantity', 0),
        'active': product.active,
        'created': product.created.strftime('%Y-%m-%d %H:%M:%S') if product.created else None

    }
    # Render the product detail template with the product context




    return render(request, 'products/product.html', context)
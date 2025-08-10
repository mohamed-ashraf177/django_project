from .models import Electronics, Grocery, Fashion, Books, Games, Cars, Computers

def categories(request):
    categories = {
        'Electronics': Electronics,
        'Grocery': Grocery,
        'Fashion': Fashion,
        'Books': Books,
        'Games': Games,
        'Cars': Cars,
        'Computers': Computers,
    }
    return {'categories': categories.keys()}

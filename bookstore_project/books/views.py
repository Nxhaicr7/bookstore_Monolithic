from django.http import JsonResponse
from .models import Book

def book_list(request):
    books = Book.objects.all()
    data = list(books.values('id', 'title', 'author', 'price', 'stock'))

    # Trả về JSON. safe=False cho phép trả về một List thay vì Dict
    return JsonResponse({'data': data}, safe=False)
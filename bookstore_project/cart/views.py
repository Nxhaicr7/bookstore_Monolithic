from django.http import JsonResponse
from django.shortcuts import get_object_or_404
from django.views.decorators.csrf import csrf_exempt  # Để Postman gửi được POST
from books.models import Book
from .models import Cart, CartItem


@csrf_exempt  # Tắt bảo mật CSRF để Postman test được
def add_to_cart(request, book_id):
    if request.method == 'POST':
        if not request.user.is_authenticated:
            return JsonResponse({'error': 'Authentication required'}, status=401)

        book = get_object_or_404(Book, id=book_id)

        # Logic thêm vào giỏ
        cart, created = Cart.objects.get_or_create(customer=request.user)
        cart_item, created = CartItem.objects.get_or_create(cart=cart, book=book)

        if not created:
            cart_item.quantity += 1
            cart_item.save()

        return JsonResponse({
            'message': 'Added to cart successfully',
            'book': book.title,
            'current_quantity': cart_item.quantity
        })

    return JsonResponse({'error': 'Method not allowed'}, status=405)


def cart_detail(request):
    if not request.user.is_authenticated:
        return JsonResponse({'error': 'Authentication required'}, status=401)

    cart, created = Cart.objects.get_or_create(customer=request.user)

    # Lấy danh sách item
    items = []
    for item in cart.items.all():
        items.append({
            'book': item.book.title,
            'price': float(item.book.price),
            'quantity': item.quantity,
            'total': float(item.total_price())
        })

    return JsonResponse({'cart_owner': request.user.username, 'items': items})
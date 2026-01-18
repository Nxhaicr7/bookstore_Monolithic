from django.urls import path
from .views import add_to_cart, cart_detail

urlpatterns = [
    path('add/<int:book_id>/', add_to_cart, name='add_to_cart'),
    path('', cart_detail, name='cart_detail'),
]
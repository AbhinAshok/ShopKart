

from django.contrib import admin
from django.urls import path
from . import views


urlpatterns = [
    
    path('cart/',views.show_cart,name='cart'),
    path('addCart/',views.add_to_cart,name='add_to_cart'),
    path('remove/<int:pk>/',views.remove_item,name='item_remove'),
    path('checkout/',views.checkout,name='checkout'),
    path('orders/',views.view_orders,name='orders'),
    
    
]
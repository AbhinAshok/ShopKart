


from django.contrib import admin
from django.urls import path
from . import views


urlpatterns = [
    path('',views.index,name='home'),
    path('products/',views.list_products,name='list_products'),
    path('product_detail/<int:pk>',views.detail_product,name='product-detail'),
    path('about/',views.about_page, name='about'),
    path('contact/',views.contact_page,name='contact'),
]

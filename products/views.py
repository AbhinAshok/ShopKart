from django.shortcuts import render
from . models import Product
from django.core.paginator import Paginator

# Create your views here.

def index(request):
    featured_products = Product.objects.order_by('priority')[:4]
    latest_products = Product.objects.order_by('-id')[:4]
    context = {
        'featured':featured_products,
        'latest':latest_products,
    }


    return render(request,'index.html', context)

def list_products(request):

    page=1
    if request.GET:
        page=request.GET.get('page',1)
    
    products=Product.objects.order_by('priority')
    product_pages=Paginator(products,2)
    products=product_pages.get_page(page)
    context ={'product_list':products}
    
    return render(request,'product.html',context)

def detail_product(request,pk):
    product=Product.objects.get(pk=pk)
    context={'product':product}


    return render(request,'product_detail.html',context)
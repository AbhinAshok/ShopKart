from django.shortcuts import render
from . models import Product
from themes.models import Contact
from django.contrib import messages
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
    product_pages=Paginator(products,8)
    products=product_pages.get_page(page)
    context ={'product_list':products}
    
    return render(request,'product.html',context)

def detail_product(request,pk):
    product=Product.objects.get(pk=pk)
    context={'product':product}


    return render(request,'product_detail.html',context)


def about_page(request):
    return render(request,'about.html')


def contact_page(request):
    

    if request.method=='POST':
        name=request.POST.get('name')
        email=request.POST.get('email')
        message=request.POST.get('message')

        Contact.objects.create(name=name,email=email,message=message)
        
        messages.success(request,"Thank you for connecting us")


        
    
    return render(request,'contact.html')


def test_function(request):
    return render(request, 'home.html')


from django.shortcuts import render,redirect
from .models import Order,OrderedItem
from products .models import Product
from django.contrib import messages
from django.contrib.auth.decorators import login_required

# Create your views here.

def show_cart(request):
    user=request.user
    customer=user.customer_profile
    cart_obj,created=Order.objects.get_or_create(
        owner=customer,
        order_status=Order.CART_STAGE
    )
    context={'cart':cart_obj}
    return render(request,'cart.html',context)


def add_to_cart(request):
    if request.POST:
        user=request.user
        customer=user.customer_profile
        quantity=int(request.POST.get('quantity'))
        product_id =request.POST.get('product_id')
        cart_obj,created=Order.objects.get_or_create(
            owner=customer,
            order_status=Order.CART_STAGE
        )
        product=Product.objects.get(pk=product_id)
        ordered_item,created=OrderedItem.objects.get_or_create(
            product=product,
            owner=cart_obj,
            
            
        )
        if created:
            ordered_item.quantity= quantity
            ordered_item.save()
        else:
            ordered_item.quantity+=quantity
            ordered_item.save()

    return redirect('cart')


def remove_item(request,pk):
    item = OrderedItem.objects.get(pk=pk)
    if item:
        item.delete()

    return redirect('cart')


def checkout(request):
    if request.method == "POST":
        user = request.user

        try:
            customer = user.customer_profile
        except:
            messages.error(request, "Customer profile not found.")
            return redirect('cart')

       
        order_obj = Order.objects.filter(
            owner=customer,
            order_status=Order.CART_STAGE
        ).first()

        
        if not order_obj:
            messages.error(request, "Your cart is empty.")
            return redirect('cart')

        cart_items = order_obj.added_items.all()

        
        if not cart_items.exists():
            messages.error(request, "Your cart is empty.")
            return redirect('cart')

        
        total = 0
        for item in cart_items:
            total += item.product.price * item.quantity

        
        order_obj.order_status = Order.ORDER_CONFIRMED
        order_obj.total_price = total
        order_obj.save()

        messages.success(
            request,
            "Your order is placed successfully. Delivery within 2 days 🚚"
        )

    return redirect('cart')


    
@login_required(login_url='account')
def view_orders(request):
    user=request.user
    customer=user.customer_profile
    all_orders = Order.objects.filter(owner=customer).exclude(order_status=Order.CART_STAGE)
    context={'orders':all_orders}


    
    
    return render(request,'order.html',context)   

        
        
        
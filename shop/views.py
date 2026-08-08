from django.shortcuts import get_object_or_404, redirect, render

from .models import CartItem, Product, SellRequest


def get_session_key(request):
    session_key = request.session.session_key
    if not session_key:
        request.session.save()
        session_key = request.session.session_key
    return session_key


def home(request):
    products = Product.objects.filter(is_active=True)[:8]
    telefonlar = Product.objects.filter(is_active=True, category=Product.CATEGORY_TELEFON)
    return render(request, 'shop/index.html', {'products': products, 'telefonlar': telefonlar})


def magazin(request):
    products = Product.objects.filter(is_active=True, category=Product.CATEGORY_TELEFON)
    return render(request, 'shop/magazin.html', {'products': products})


def product_detail(request, slug):
    product = get_object_or_404(Product, slug=slug, is_active=True)
    return render(request, 'shop/product_detail.html', {'product': product})


def add_to_cart(request, slug):
    product = get_object_or_404(Product, slug=slug, is_active=True)
    session_key = get_session_key(request)
    cart_item, created = CartItem.objects.get_or_create(session_key=session_key, product=product)
    if not created:
        cart_item.quantity += 1
        cart_item.save()
    return redirect('cart')


def cart(request):
    session_key = get_session_key(request)
    items = CartItem.objects.filter(session_key=session_key)
    total = sum(item.total_price for item in items)
    return render(request, 'shop/cart.html', {'items': items, 'total': total})


def remove_cart_item(request, item_id):
    session_key = get_session_key(request)
    item = get_object_or_404(CartItem, id=item_id, session_key=session_key)
    item.delete()
    return redirect('cart')


def checkout(request):
    session_key = get_session_key(request)
    items = CartItem.objects.filter(session_key=session_key)
    total = sum(item.total_price for item in items)
    if request.method == 'POST':
        items.delete()
        return render(request, 'shop/checkout.html', {'success': True})
    return render(request, 'shop/checkout.html', {'items': items, 'total': total})


def sell(request, slug=None):
    product = None
    if slug:
        product = get_object_or_404(Product, slug=slug, is_active=True)
    if request.method == 'POST':
        name = request.POST.get('name', '')
        email = request.POST.get('email', '')
        phone = request.POST.get('phone', '')
        message = request.POST.get('message', '')
        sell_request = SellRequest.objects.create(
            product=product,
            name=name,
            email=email,
            phone=phone,
            message=message,
        )
        return render(request, 'shop/sell.html', {'success': True, 'sell_request': sell_request, 'product': product})
    return render(request, 'shop/sell.html', {'product': product})

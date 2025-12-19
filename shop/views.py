from django.shortcuts import render
from .models import Product
from django.shortcuts import get_object_or_404
from django.shortcuts import redirect
from .models import Order, OrderItem
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login


def index(request):
    return render(request, 'shop/index.html')

def catalog(request):
    products = Product.objects.filter(is_active=True).order_by('-id')
    return render(request, 'shop/catalog.html', {'products': products})

def product(request):
    return render(request, 'shop/product.html')

def cart(request):
    return render(request, 'shop/cart.html')

def contacts(request):
    return render(request, 'shop/contacts.html')

def product_detail(request, slug):
    product = get_object_or_404(Product, slug=slug, is_active=True)
    return render(request, 'shop/product_detail.html', {'product': product})

def cart_add(request, product_id):
    if request.method != 'POST':
        return redirect('product_detail', slug=Product.objects.get(id=product_id).slug)

    cart = request.session.get('cart', {})  
    pid = str(product_id)

    if pid in cart:
        cart[pid]['qty'] += 1
    else:
        cart[pid] = {'qty': 1}

    request.session['cart'] = cart
    request.session.modified = True

    return redirect('cart')

def cart(request):
    cart = request.session.get('cart', {})  # dict
    ids = [int(pid) for pid in cart.keys()] if cart else []

    products = Product.objects.filter(id__in=ids, is_active=True)
    products_by_id = {p.id: p for p in products}

    items = []
    total_qty = 0
    total_sum = 0

    for pid_str, data in cart.items():
        pid = int(pid_str)
        p = products_by_id.get(pid)
        if not p:
            continue

        qty = int(data.get('qty', 0))
        line_sum = p.price * qty

        items.append({
            'product': p,
            'qty': qty,
            'line_sum': line_sum,
        })

        total_qty += qty
        total_sum += line_sum

    return render(request, 'shop/cart.html', {
        'items': items,
        'total_qty': total_qty,
        'total_sum': total_sum,
    })

def cart_inc(request, product_id):
    if request.method != 'POST':
        return redirect('cart')

    cart = request.session.get('cart', {})
    pid = str(product_id)

    if pid in cart:
        cart[pid]['qty'] += 1
    else:
        cart[pid] = {'qty': 1}

    request.session['cart'] = cart
    request.session.modified = True
    return redirect('cart')


def cart_dec(request, product_id):
    if request.method != 'POST':
        return redirect('cart')

    cart = request.session.get('cart', {})
    pid = str(product_id)

    if pid in cart:
        cart[pid]['qty'] -= 1
        if cart[pid]['qty'] <= 0:
            del cart[pid]

    request.session['cart'] = cart
    request.session.modified = True
    return redirect('cart')


def cart_remove(request, product_id):
    if request.method != 'POST':
        return redirect('cart')

    cart = request.session.get('cart', {})
    pid = str(product_id)

    if pid in cart:
        del cart[pid]

    request.session['cart'] = cart
    request.session.modified = True
    return redirect('cart')



def checkout(request):
    cart = request.session.get('cart', {})
    if not cart:
        return redirect('cart')

    # соберём items и сумму так же, как в cart()
    ids = [int(pid) for pid in cart.keys()]
    products = Product.objects.filter(id__in=ids, is_active=True)
    products_by_id = {p.id: p for p in products}

    items = []
    total_sum = 0

    for pid_str, data in cart.items():
        pid = int(pid_str)
        p = products_by_id.get(pid)
        if not p:
            continue
        qty = int(data.get('qty', 0))
        if qty <= 0:
            continue
        line_sum = p.price * qty
        items.append((p, qty, p.price))
        total_sum += line_sum

    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        phone = request.POST.get('phone', '').strip()
        address = request.POST.get('address', '').strip()
        comment = request.POST.get('comment', '').strip()

        # мини-валидация
        if name and phone:
            order = Order.objects.create(
                user=request.user if request.user.is_authenticated else None,
                name=name,
                phone=phone,
                address=address,
                comment=comment,
                total_sum=total_sum
            )

            for p, qty, price in items:
                OrderItem.objects.create(
                    order=order,
                    product=p,
                    price=price,
                    qty=qty

                )

            # очистить корзину
            request.session['cart'] = {}
            request.session.modified = True
            

            return render(request, 'shop/checkout_success.html', {'order': order})

    return render(request, 'shop/checkout.html', {
    'items': items,
    'total_sum': total_sum,
})
from .models import Order

def order_detail(request, order_id):
    order = get_object_or_404(Order, id=order_id)
    return render(request, 'shop/order_detail.html', {'order': order})


def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('index')
    else:
        form = UserCreationForm()

    return render(request, 'registration/register.html', {'form': form})
